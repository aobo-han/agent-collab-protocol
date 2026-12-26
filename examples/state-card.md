# Example State Card

```yaml
id: card-2026-07-04-001
project: agent-collaboration-protocol
created_at: "2026-07-04T02:00:00Z"
created_by:
  type: human_agent_session
  human: "project-owner"
  agent: "research-agent"
status: proposed
summary: "Explored whether teams need a shared state layer for multi-agent collaboration."
items:
  - type: fact
    text: "Sharing full agent transcripts can create noise and privacy concerns."
    evidence:
      - "conversation-summary"
    confidence: high
    status: proposed

  - type: assumption
    text: "Teams will increasingly use multiple specialized agents in parallel."
    evidence: []
    confidence: medium
    status: proposed

  - type: decision
    text: "The first public artifact should be an RFC-style open repository, not a finished product pitch."
    owner: "project-owner"
    status: confirmed

  - type: open_question
    text: "Should this protocol start as YAML files, a GitHub app, or a browser extension?"
    owner: "community"
    status: proposed

  - type: risk
    text: "If the schema becomes too complex, nobody will maintain it."
    confidence: high
    status: proposed

  - type: rejected_path
    text: "Sharing complete private chat logs by default."
    reason: "Too noisy, privacy-sensitive, and likely to spread unverified assumptions."
    status: proposed
```
