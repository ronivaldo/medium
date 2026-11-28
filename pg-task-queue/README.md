# PostgreSQL Task Queue

Demonstração local: FastAPI, uma tabela PostgreSQL, um produtor e dois workers HTTP. Python 3.11 ou 3.12 recomendado. Sem Docker.

## Instalação

```bash
python -m venv .venv
```

Ative o ambiente em cada terminal: Linux/WSL `source .venv/bin/activate`; PowerShell `.\.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
```

## Demonstração (quatro terminais)

```bash
# Terminal 1: inicia também o banco embutido
python -m uvicorn app:app --host 127.0.0.1 --port 8000
# Terminal 2
python worker.py worker-1
# Terminal 3
python worker.py worker-2
# Terminal 4
python producer.py 30
```

Abra http://127.0.0.1:8000/docs para Swagger, `/tasks` para a lista e `/stats` para os totais. Os workers calculam o quadrado de um número, com um pequeno atraso aleatório definido pelo produtor. Ctrl+C encerra cada processo. O banco local permanece em `pgdata/`. Não execute como root no Linux.

Para simular uma falha, crie uma tarefa no Swagger com `{"payload":{"number":7,"fail":true}}`. Para simular um worker morto, crie `{"payload":{"number":7,"seconds":15}}`, encerre o worker que a reservou e observe outro worker retomá-la após 30 segundos.

## Testes

```bash
python -m pytest -v
```

Os testes de integração criam um banco embutido separado em uma pasta temporária. Incluem concorrência, bloqueio explícito de linha, recuperação de lease, rejeição de token antigo, cinco falhas e expiração da última tentativa. Dois testes unitários verificam o processamento.

Validação no ambiente de criação: compilação Python e dois testes unitários passaram. Os cinco testes de integração não foram executados com PostgreSQL, pois o ambiente não tem servidor/driver e não permite baixar dependências. Não é uma validação de desempenho.

## PostgreSQL existente (opcional)

Crie um banco vazio exclusivo para a demonstração. Configure `DATABASE_URL=postgresql://usuario:senha@localhost:5432/fila` (`export DATABASE_URL=...` no Bash; `$env:DATABASE_URL='...'` no PowerShell). A API cria a tabela automaticamente. Se a instalação do banco embutido não funcionar, instale apenas `fastapi uvicorn 'psycopg[binary]' httpx pytest` e use essa URL.

Atenção: os testes com banco externo truncam a tabela `tasks`. Só rode com uma base descartável e `ALLOW_TEST_TRUNCATE=yes`.

## Semântica e limites

- Reserva atômica com `FOR UPDATE SKIP LOCKED` e `UPDATE RETURNING`; conexão e transação encerradas antes do processamento remoto.
- Cada reserva tem UUID e prazo de 30 segundos (variável `LEASE_SECONDS`). A tentativa é contabilizada na reserva. Não há heartbeat nesta versão; mantenha tarefas abaixo do prazo.
- Entrega com possibilidade de repetição (at-least-once, limitada a cinco tentativas), não exactly-once. Efeitos externos precisam ser idempotentes pelo ID da tarefa.
- A recuperação é sob demanda, sem processo adicional. `/tasks` exibe estado persistido; `/stats` contabiliza leases expirados recuperáveis como pendentes.
- Sem autenticação, TLS, paginação, pooling ou backoff de tarefas; mantenha em localhost. O exemplo abre uma conexão por consulta para facilitar a leitura. Não use como produção sem revisão.
- O produtor HTTP não implementa transactional outbox com outra tabela de negócio. Para atomicidade com pedidos, inserir pedido e tarefa na mesma transação no backend que possui o banco.
