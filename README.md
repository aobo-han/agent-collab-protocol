# Agent Collaboration Protocol

A public RFC for how multiple humans and AI agents can share project context without dumping full private chat logs.

Languages: [English](README.md) | [简体中文](README.zh-CN.md)

## Try a handoff

Read the [SQLite retry handoff](examples/agent-loop-retry.yaml): it links the original reproduction to a proposed fix and regression test, all pending review. Validate a single UTF-8 YAML or JSON file locally with Python 3.10+:

```bash
python -m pip install -r requirements.txt
python validate.py examples/agent-loop-retry.yaml
python validate.py examples/confirmed.json
python -m unittest discover -s tests -v
```

Try `python validate.py examples/invalid/missing-evidence.json` to see the error at `$.items[0]`. Exit codes: 0 valid, 1 schema violation, 2 input or usage error.

The [draft schema v0.1.0](state-card.schema.json) requires one top-level `summary` and explicit card and item statuses. `stale` is a status. A `confirmed` fact needs a nonempty evidence list or a named reviewer. Validation checks structure, not truth or approval. See the [protocol](protocol.md) for equivalent YAML and JSON examples.

### Export and review

Export the sample to a **new** JSON file. To try an item-level review, mark
the first claim as disputed in a separate copy:

```bash
python handoff.py examples/agent-loop-retry.yaml draft.json
python handoff.py draft.json reviewed.json --item 1 --status challenged --reviewer demo
python validate.py reviewed.json
```

Items are numbered from 1. A review records one decision and a supplied name;
it does not verify identity or approve the whole card. Keep the previous file
for history. Existing files are never overwritten.

## The Problem

AI-native work is becoming more fragmented.

One person may discuss architecture with a coding agent. Another may explore product requirements with a research agent. A third may ask a design agent to critique the user experience. At the end, everyone often shares a Markdown summary, a pull request, a document, or a screenshot.

That loses important context:

- what was assumed
- what was verified
- what was rejected
- what remains uncertain
- what needs human judgment
- why an agent reached a conclusion
- whether another agent is working from stale or incorrect information

Sharing full chat transcripts is not a good answer either. They are noisy, private, hard to scan, and can contaminate other agents with unverified assumptions.

## The Idea

Instead of sharing every conversation, agents should publish structured state cards into a shared project layer.

Each agent keeps its own private working conversation, but exposes only the minimum useful collaboration state:

- facts
- assumptions
- decisions
- open questions
- risks
- blockers
- artifacts
- evidence links
- stale or superseded items

Humans can confirm, reject, merge, or mark these items as outdated.

This project is not a finished product. It is an open idea and protocol sketch.

## Core Principle

Do not share full thought streams by default.

Share structured, reviewable, source-linked collaboration state.

## Why This Matters

As AI agents become common in software, research, product, and operations work, teams will need a way to coordinate many parallel agent sessions without creating context chaos.

Current tools are good at conversations, documents, issues, pull requests, and tasks. They are less good at representing the living state between private agent reasoning and public team decisions.

This protocol explores that missing layer.

## Repository Structure

- [problem.md](problem.md): detailed problem statement
- [protocol.md](protocol.md): first draft of the shared state protocol
- [mvp.md](mvp.md): smallest useful product shape
- [examples/state-card.md](examples/state-card.md): example status card
- [drafts/ask-hn.md](drafts/ask-hn.md): public post draft for discussion
- [CONTRIBUTING.md](CONTRIBUTING.md): how to contribute

## Non-Goals

This is not trying to:

- replace GitHub, Linear, Slack, Notion, or issue trackers
- expose every private conversation
- force agents to agree automatically
- build a fully autonomous company simulator
- decide what is true without human review

The goal is narrower: define a simple shared state layer for multi-agent collaboration.

## Open Questions

- What is the smallest useful state schema?
- Should agents be allowed to mark facts as confirmed, or only humans?
- How should conflicts between agents be represented?
- How should old assumptions expire?
- What evidence should be required before a claim enters shared state?
- Can this be implemented as a GitHub app, local workspace file, browser extension, or Slack bot?

## Chinese Version

See [README.zh-CN.md](README.zh-CN.md).

## License

MIT. Use, fork, remix, or turn this into a real tool.
