# Business Knowledge as Code (BKaC)

A lightweight, AI-native methodology for building living business documentation from existing technical specifications, code, tests and organizational evidence. This is a proposed methodology inspired by established practices, not a formal standard or a certified implementation of any standard.

## Quick start

1. Copy `METHODOLOGY.md`, `TEMPLATES.md` and `prompts/` to a convenient location in your project or give your coding agent access to these files. Keep them outside the generated `business/` directory.
2. Run the instructions in [`prompts/01-bootstrap.md`](prompts/01-bootstrap.md). The agent reads the methodology and templates, inspects the permitted sources and creates `business/`. `specs/` is read-only evidence.
3. Review the generated scope, business rules, metrics and unresolved questions with the responsible business owners. Approve individual records or reviewable batches, not an unqualified blanket approval.
4. Whenever sources or behavior change, run [`prompts/02-update.md`](prompts/02-update.md) with the relevant base revision, target revision and/or new evidence.
5. Run [`prompts/03-audit.md`](prompts/03-audit.md) before approving a material update. Use [`prompts/04-answer.md`](prompts/04-answer.md) for business questions or before planning a feature.

Example commands to give to any file-capable coding agent (not shell commands):

> Read METHODOLOGY.md, TEMPLATES.md and prompts/01-bootstrap.md. Execute the bootstrap protocol in this repository. Read specs/ and the permitted business-inputs/; inspect implementation and tests only as evidence. Write only to business/. Use pt-BR for business prose.

> Read METHODOLOGY.md, TEMPLATES.md and prompts/02-update.md. Update business/ from the change between revisions BASE and TARGET and from the new meeting transcript at the supplied path. Keep approved policies separate from observed behavior and report the review requirements.

> Read prompts/03-audit.md, METHODOLOGY.md and TEMPLATES.md. Audit the affected business records without silently correcting them. Return the report and review gates.

## Files in this kit

- `METHODOLOGY.md`: operational contract, hierarchy, evidence model, lifecycle and quality gates.
- `TEMPLATES.md`: front matter and reusable document structures.
- `prompts/`: four agent workflows (bootstrap, update, audit and query).
- `ARTICLE.md`: standalone English draft for Medium, positioned as a continuation of the original technical documentation article.

This is a documentation/prompt kit, not a compiled application. It does not require a database, a vector index, an agent framework or a paid service. A file-capable agent and an appropriate permissions model are sufficient for the initial workflow. Git is recommended for review and historical versions. The prompts have not been executed against a real repository in this delivery. Do not assume they enforce access control or guarantee semantic accuracy: apply repository permissions, review and CI independently.
