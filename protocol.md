# Protocol Draft

This is an early sketch of a shared state protocol for multi-agent collaboration.

## State Card

An agent publishes a state card when a work session reaches a meaningful checkpoint.

The [draft schema](state-card.schema.json) defines one JSON or YAML document.
Its `$id`, `urn:agent-collab-protocol:state-card:0.1.0`, identifies version
0.1.0 of the card contract. The validator reads the bundled schema offline;
the identifier is not a download URL or an extra field on the card.
Require `id`, `project`, a timestamp with an offset (`created_at`), `created_by`,
one top-level `summary`, `status`, and at least one item. Authors use `type`
(`human` or `agent`) and `name`; a `human_agent_session` names both `human`
and `agent`. Optional `session` metadata may flag private transcript availability.
Each item needs its own `type`, `text` and `status`. Status never cascades.
The YAML and JSON below describe the same fictional card.

```yaml
id: card-0001
project: example-project
created_at: "2026-07-04T00:00:00Z"
created_by:
  type: agent
  name: coding-agent-a
summary: "Investigated authentication flow."
status: proposed
items:
  - type: fact
    text: "The login flow stores access tokens in local storage."
    evidence:
      - "src/auth/session.ts"
    confidence: high
    status: proposed
```

## Item Types

### fact

A claim believed to be true based on evidence.

Facts should include evidence whenever possible.

### assumption

A claim currently used for reasoning but not yet verified.

Assumptions should be easy to expire or challenge.

### decision

A choice that has been made by an authorized person or process.

Decisions should include the decision owner.

### open_question

Something that needs an answer before work can proceed confidently.

### risk

Something that may cause failure, regression, delay, security exposure, or user confusion.

### blocker

Something currently preventing progress.

### artifact

A produced file, branch, pull request, design, document, dataset, script, or external link.

### rejected_path

An explored option that should not be repeated unless new information appears.

## Review Status

Each card and item must have one status. `stale` is a status, never a type:

- proposed: submitted for review, not yet accepted
- confirmed: reviewed and accepted by a human or trusted process
- challenged: disputed or needs verification
- rejected: reviewed and rejected
- superseded: replaced by newer information
- stale: possibly outdated

## Governance Rules

1. Agents may propose state.
2. Humans or trusted automation should confirm important facts and decisions.
3. A `confirmed` fact must have a nonempty `evidence` list of nonblank sources or a nonblank `reviewer`. Validation checks presence, not truth, source availability or reviewer authority.
4. Assumptions must be visible as assumptions.
5. Rejected paths should be preserved to avoid repeated work.
6. Old state should be easy to mark stale.
7. Private transcripts should be optional and access-controlled.

## Minimal JSON Shape

```json
{
  "id": "card-0001",
  "project": "example-project",
  "created_at": "2026-07-04T00:00:00Z",
  "created_by": {
    "type": "agent",
    "name": "coding-agent-a"
  },
  "status": "proposed",
  "summary": "Investigated authentication flow.",
  "items": [
    {
      "type": "fact",
      "text": "The login flow stores access tokens in local storage.",
      "evidence": ["src/auth/session.ts"],
      "confidence": "high",
      "status": "proposed"
    }
  ]
}
```

## Design Bias

Prefer a small schema that people actually use over a complete ontology that nobody maintains.
