# Markdown templates

Use only relevant fields. Do not leave fictional values in generated knowledge. Placeholder values below are illustrative and must be replaced or explicitly marked unknown. Use ISO 8601 dates; omit effective dates if unknown rather than guessing. For every factual paragraph or table row cite precise evidence inline, or mark the claim inferred or unknown. Use relative Markdown links to actual targets and stable anchors.

## Common record front matter

```yaml
---
id: BR-0001
type: rule
title: Short business title
domain: DOM-0001
perspective: normative
review_status: needs_review
implementation_status: unknown
owner_role: unknown
last_reviewed: null
approved_by: null
approval_source: null
effective_from: null
effective_to: null
aliases: []
sources: []
related: []
---
```

For `sources` use entries like `{id: SRC-0001, locator: "section 4.2, revision 3"}`. For `related` use `{id: PROC-0001, relation: applies_to}`. Include actual relative links in body or a References section; catalog resolves IDs. Separate previous approval and effective dates from current draft; approved assertions require actual approval source. Scope metadata may be expanded when rules differ by region, product, audience or channel. Source records use their own minimal schema below. For overview/index files use a header plus status/scope and links, not all atomic metadata.

## L0 — context.md

- Executive summary: what the organization does and why.
- Scope and boundaries: organization vs system; what is outside scope.
- Products/services or public services; beneficiaries/clients; value and mission.
- Actors and accountable roles.
- Business model and main flows of value; do not assume revenue in public service.
- Known governing policies, operating markets, currencies, time zones, environment and effective dates when relevant.
- Links to domains, journeys, glossary and unresolved questions.

## L1 — domain README

- Domain ID and summary; purpose and ownership.
- Capabilities (each with stable CAP ID and link or anchor).
- Actors, input/output, boundaries and interactions with other domains.
- Main entities and lifecycle summary.
- Key features, processes, rules, decisions and metrics — linked, not copied.
- Gaps and review status.

## L2 — feature

- Summary and actor/goal.
- Preconditions, trigger and expected outcomes.
- Main observable behavior and alternative/exception behavior.
- Allowed actor actions and business authorization constraints.
- Related process, entity and rule links.
- Acceptance examples (Given/When/Then) including a negative or boundary case when relevant.
- Evidence by claim; current vs intended behavior; unknowns.

## L2 — process / journey

- Objective, actor(s), trigger, scope, start and completion criteria.
- Inputs and outcomes.
- Normal steps, decisions, alternatives and exception handling.
- State transitions (from, event, condition, to, consequence).
- Cross-domain handoffs; governing rule links.
- Optional Mermaid flowchart written in business terms; no implementation detail.
- Evidence and review gaps.

## L3 — entity

- Definition, identity and aliases; distinguish similar concepts.
- Business attributes and their meanings (not a database schema).
- Relationships and cardinality if supported.
- Lifecycle and valid states, referencing rules/transitions.
- Evidence and unknowns.

## L3 — rule

- One explicit statement in natural business language.
- Motivation (if known), scope, conditions, result or prohibition.
- Exceptions and their governing rules (or unknown).
- Decision table when useful; explicit default, precedence, or uncovered cases.
- Positive, negative and boundary examples, marked synthetic unless evidence exists.
- Related processes/features/metrics and evidence.

### Example — illustrative, not an actual company policy

```markdown
---
id: BR-0001
type: rule
title: Refund eligibility for used tickets
domain: DOM-0001
perspective: proposed
review_status: needs_review
implementation_status: unknown
owner_role: unknown
sources: []
related: []
---
# Refund eligibility for used tickets

## Statement
A ticket recorded as used is not eligible for a standard refund.

## Scope
Standard voluntary refunds. Mandatory legal or contractual exceptions have not been established.

## Decision table
| Ticket used? | Standard refund eligible under this rule? |
|---|---|
| Yes | No |
| No | Not determined by this rule; evaluate remaining conditions |
| Unknown | Undetermined; requires verification |

## Example (synthetic)
Given a used ticket, when its holder requests a standard refund, then the request is ineligible under this proposed rule.

## Evidence
None. Illustrative proposal only; requires owner review and applicability check.
```

## L3 — metric

- Business question answered, definition, owner, units and interpretation.
- Population and grain (order, transaction, person, day, etc.).
- Formula with defined operands; aggregation and denominator (if any).
- Inclusion/exclusion, states and filters; cancellations, reversals and deduplication.
- Date basis, period boundary/timezone, currency/FX, precision and rounding.
- Dimensions and whether additive across them; empty/null/zero-denominator handling.
- Worked synthetic example and boundary scenarios; distinguish observed results from examples.
- Related entities, rules, reports and sources; version/effective dates; open questions.

### Example — illustrative only

```markdown
---
id: KPI-0001
type: metric
title: Net retained service fees
domain: DOM-0002
perspective: proposed
review_status: needs_review
implementation_status: unknown
owner_role: finance
sources: []
related: []
---
# Net retained service fees

## Meaning
Operational metric of service fees retained after refunds of those same fees.
This is not a definition of statutory accounting revenue, profit or cash balance.

## Formula
Retained fees = qualifying recognized service fees - service fees reversed for the selected period.

## Proposed scope for example
Grain: unique fee/reversal movement; event date of the fee or reversal;
period is a half-open interval in the reporting timezone; BRL; sum in cents.
Do not count duplicate movements. Principal ticket amounts are excluded.

## Example (synthetic)
R$ 7,500 qualifying fees minus R$ 500 fee reversals = R$ 7,000.

## Pending definitions
Which statuses qualify? What event recognizes a fee? What timezone applies?
Are taxes, waived fees and chargebacks handled separately? What is the accounting basis?
Do not use this metric as approved until these definitions are settled.

## Evidence
None — synthetic example only.
```

## L3 — decision

- What was decided, by whom and when; distinguish proposal from approval.
- Context/problem, alternatives considered and known rationale.
- Scope, effective date, conditions, affected IDs and implementation status.
- Source pointer to approval/decision and any superseded decisions.
- Open questions; do not invent rationale or approval.

## Source record

```yaml
---
id: SRC-0001
type: source
kind: meeting
source_date: null
ingested_on: null
revision_or_digest: unknown
access_scope: restricted
locator: "Authorized source locator, if permissible"
---
```

- Title, origin/authority and applicability; target environment/version if relevant.
- Precise sections, timestamps, symbols or test cases used; no sensitive raw excerpts.
- Observed dates/effective dates, limitations and related/superseding sources.
- Links to records supported or affected (derive backlinks when possible).

## governance/open-questions.md

| ID | Question or conflict | Affected IDs | Evidence and scope | Accountable role | Status | Resolution reference |
|---|---|---|---|---|---|---|

Preserve rejected alternatives where significant. Never hide open conflicts in polished summaries.

## governance/runtime.md

- Run ID, stage, scope, target revision and last successful processed baseline.
- Source inventory: ID, locator, revision/digest, state (pending/processed/failed/excluded), affected IDs and exclusion reason.
- Completed and pending batches; blockers and review queue references.
- Coverage: eligible sources processed / eligible sources inventoried; evidence-linked claims / claims sampled or checked; approvals by type; unreviewed gaps. State denominators and scope; never claim semantic completeness from file coverage.

## governance/changes.md

- Date and target revision, reason and sources.
- Semantic change: what business behavior/intent changed; before/after, effective date if known.
- Affected IDs and summary links; approval and review requirements; baseline advancement decision.

## catalog.md (generated)

| ID | Type | Title/link | Concise summary | Perspective | Review status | Related IDs |
|---|---|---|---|---|---|---|

Generate from canonical records and anchored entries. Include retired IDs with replacement links. Do not include unapproved claims as approved or duplicate the full content.
