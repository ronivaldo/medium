# Stop Documenting Code. Start Documenting the Business: One AI Agent, a Living Knowledge Base

*How to turn technical documentation, source code, meeting transcripts and business decisions into a versioned, AI-native knowledge base — using nothing but Markdown.*

In a [previous article](https://medium.com/@ronivaldo/stop-writing-docs-by-hand-one-agent-ai-command-to-document-your-entire-codebase-c28c9cc720cd), I proposed an autonomous documentation agent that could inspect an entire codebase, build an architectural overview, document files, map dependencies and generate a developer guide. Everything ended up in a `specs/` directory. I still think that is a useful starting point. But the more I thought about what an AI agent needs to understand a system, the more I realized that we were documenting only half of the story.

Imagine a ticketing platform. I can have a perfectly documented payment service, every API endpoint explained, every database table mapped and every dependency represented in a diagram. And yet, if someone asks me how the company calculates its monthly revenue, whether a refund is allowed after a ticket has been used, or which conditions prevent a customer from completing a purchase, that technical documentation may not be enough. I need to know what the business means by revenue, what it has agreed to do, what the system actually does and where those answers came from.

Those are not questions about software architecture. They are questions about business knowledge.

## The big idea: Business Knowledge as Code

I want to take the same autonomous documentation approach and change its unit of analysis. Instead of instructing an agent to document every file, I want it to identify business domains, capabilities, entities, processes, features, rules, decisions and metrics. I call this proposed methodology **Business Knowledge as Code (BKaC)**. The term here describes a lightweight approach, not a formal industry standard.

My test for good business documentation is simple: if I replace Python with another language, PostgreSQL with another database, or rewrite the entire system tomorrow, most of the business documentation should remain valid. If a definition of revenue depends on the name of a SQL table, I have probably described its implementation rather than its meaning.

The idea is not to discard technical documentation. The `specs/` directory becomes one of the sources from which the agent can discover functional knowledge. The result goes into a separate `business/` directory.

## We already have useful standards. Why not combine them?

Business architects use capability maps to describe what an organization can do. Domain-driven design emphasizes business language and domain boundaries. The [Business Rules Manifesto](https://www.businessrulesgroup.org/brmanifesto.htm) argues for explicit, independently managed rules, while [SBVR](https://www.omg.org/spec/SBVR/) provides a way to formalize business vocabularies and rules. [BPMN](https://www.omg.org/bpmn/) represents processes; [DMN](https://www.omg.org/dmn/) represents decisions. [Given–When–Then](https://agilealliance.org/glossary/given-when-then/) helps make behavior testable. [Diátaxis](https://diataxis.fr/) is also useful for thinking about the different needs of documentation readers.

I do not want to turn this into another heavyweight enterprise architecture exercise. I want to borrow the useful ideas and express them in plain Markdown. No formal BPMN engine, graph database or vector store is required to start. I want files that both a business analyst and a coding agent can navigate, review and update.

## The inputs are much bigger than a codebase

The interesting part begins when I give the agent more than source code. Existing technical documentation, product requirements, user manuals, contracts, reports, screenshots and meeting transcripts can all contain valuable information. A public organization can also have regulations, administrative procedures and official decisions that determine how its services must operate.

However, I do not want to dump every transcript into a giant knowledge base. I want the agent to extract the business knowledge: a new rule, a clarification, a proposal, a decision or an unanswered question. The original artifact remains evidence, with a precise reference and version. The extracted knowledge gets a canonical home in the right business domain. Confidential evidence must remain in an authorized location; a generated summary must not bypass its access restrictions.

Before doing that, I want the agent to establish context. What does this organization do? Who does it serve? What is inside the system's scope? Which policies and roles govern the business? An industry model is useful as a starting hypothesis, but it is not evidence that a specific company operates that way. If the agent cannot establish something, it should ask or record an explicit gap instead of filling it with a plausible answer.

## The documentation must have levels

If I need to feed an AI agent hundreds of pages just to explain what a company does, the documentation architecture has failed. If I have only an executive summary, the agent cannot safely implement or explain a specific rule. I need both, connected through progressive levels of detail.

At L0 I keep the organization's purpose, actors, value proposition and system boundaries. L1 describes each business domain and its capabilities. L2 describes the features, processes and journeys that deliver those capabilities. L3 contains the atomic knowledge: business rules, conceptual entities, decisions and precisely defined metrics. Underneath these levels is an evidence layer.

A question such as “What does this organization do?” may need only L0. “How do refunds work?” requires the relevant domain and process. “Can a used ticket be refunded?” takes the agent to a specific rule and possibly its evidence. This is progressive disclosure applied to business knowledge. I don't need to load everything into context every time.

The directory can start like this:

```text
business/
  README.md
  context.md
  glossary.md
  catalog.md
  domains/
    README.md
    sales/
      README.md
      features/
      processes/
      entities/
      rules/
      metrics/
      decisions/
    finance/
  journeys/
  sources/
  governance/
    runtime.md
    open-questions.md
    changes.md
```

Not every domain needs every folder. I would create them as the knowledge grows. `README.md` files serve as small navigation maps, and a generated `catalog.md` maps stable identifiers to canonical documents. A rule has one home; other files link to it. A document can move without changing its identity. This gives us a simple knowledge graph in Markdown without the overhead of a graph database.

## The most important part: separating what is from what should be

Suppose a meeting transcript says that a ticket should not be refundable after it has been used. The code, however, appears to allow refunds in some situations. Which source should the agent believe?

That is the wrong question. The transcript may contain an unapproved proposal, an approved policy, or a recollection of a current rule. The code describes behavior at a specific revision, but does not necessarily establish what is deployed or what the business intends. These are different statements about reality.

I want every important record to distinguish perspective (observed, normative or proposed), review status and implementation status. An approved policy may be partially implemented. A production observation may be real without being an approved policy. A proposal may be valuable but not yet effective. If they conflict, the agent should preserve both interpretations, cite their evidence and record a question for the business owner. It should never silently rewrite the approved rule to match the implementation.

For example, a hypothetical rule record could look like this:

```markdown
---
id: BR-0001
type: rule
title: Refund eligibility for used tickets
perspective: proposed
review_status: needs_review
implementation_status: unknown
---
# Refund eligibility for used tickets

A used ticket is not eligible for a standard refund.

Scope: voluntary standard refunds. Mandatory exceptions
have not yet been established.

Evidence: none — illustrative proposal only.
```

An actual record would also link to its affected processes, source locations, scope, exceptions, owner and review history. I want this kind of honesty built into the documentation, rather than a beautifully written document that hides how much the agent does not know.

## Business metrics deserve their own documentation

This is one of the reasons I would not reduce business documentation to feature descriptions. Imagine a marketplace that sells R$100,000 in tickets. For an illustrative scenario, suppose its qualifying service fees are R$7,500 and it reverses R$500 in those fees. The resulting retained service fees are R$7,000 under that simplified definition. The R$100,000 in sales is not automatically the marketplace's revenue, and the R$7,000 is not automatically its accounting revenue or profit either.

A proper metric document must explain its meaning, unit, grain, period, qualifying population, statuses, exclusions, duplicate handling, reversals, rounding, dimensions and effective version. It must define what date determines inclusion and which time zone applies. The formula and worked examples should be understandable without reading SQL. If the accounting definition is not established, the document should explicitly say so. The implementation can be traced through evidence references when needed.

This is where a Markdown knowledge base starts to become more than documentation: it provides the semantic layer that helps a developer, a manager or an AI agent ask and answer the same business question consistently.

## One master prompt, several disciplined phases

The agent should first establish scope and inventory its sources, then propose a domain map. It should extract and reconcile business knowledge, write canonical records, build summaries from those records, generate links and finally audit the result. As in my previous article, a `runtime.md` file tracks progress and lets the agent resume after an interruption. But this time processing every file is not the same as completing the mission. I care about evidence coverage, semantic consistency and unresolved questions, not just a progress bar at 100%.

The repository kit accompanying this methodology contains four prompts: bootstrap, incremental update, audit and business Q&A. The master instruction can be summarized as:

> Build a versioned business knowledge base from the permitted sources. Organize knowledge by business domain, not code structure. Separate observed behavior, intended policy and proposals. Use stable IDs, canonical Markdown records, precise evidence references and progressively detailed summaries. Record contradictions and unknowns. Never invent business rules, metric definitions or approval. Do not change implementation.

The complete prompt is deliberately more explicit about evidence, review, scope and recovery. I would rather give the agent a repeatable protocol than ask it to “document the business” and hope for the best.

## Documentation is only useful if it survives the next change

Imagine that next week a developer changes refund eligibility. I do not want to regenerate the entire knowledge base. I want the maintenance agent to compare the source changes with the last processed baseline, find affected rules, processes, decisions and metrics, then update only those artifacts and their summaries. A meeting may create a proposed rule today, an authorized decision may establish a future effective date tomorrow, and implementation evidence may arrive later. Each event should be represented accurately.

Git gives us history, review and diffs, while stable IDs and source references give us impact analysis. A lightweight CI check can validate links, unique IDs and metadata. Semantic changes still require business review; an agent must not grant its own approval. Changes to code alone should not automatically change what a business rule says the organization ought to do.

I would also add a short instruction to the coding agent's project guide: before implementing anything that changes business behavior, read the relevant business domain, follow the rule and metric references, and surface contradictions. After implementation, run the maintenance protocol. That creates a feedback loop: the documentation guides the development, and development provides new evidence for documentation.

## What I want to achieve

I am not trying to build an AI that replaces every business analyst or magically understands an organization from its repository. I am trying to make the organization's knowledge explicit, navigable, traceable and much easier to maintain. The agent handles the labor-intensive work of reading, organizing, linking and identifying inconsistencies. Business owners remain responsible for validating the meanings that matter.

My previous article was about helping an AI understand how a system was built. This one is about helping the AI understand why the system exists, what it does and what rules govern it. And once that knowledge is available as small, connected, versioned Markdown files, I believe it becomes useful far beyond documentation — from onboarding and feature design to testing, audit and the next generation of AI agents.

The goal is not more documentation. The goal is a system whose business knowledge doesn't disappear when a person leaves, a meeting ends or a line of code changes.

---

Suggested repository placement: `business_knowledge_as_code/` alongside the original `project_documentation/`. The kit is a methodology and prompt prototype; no empirical performance or adoption claims are made here. Add the public repository link only after the files are actually published.
