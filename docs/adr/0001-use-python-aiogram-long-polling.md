---
status: Accepted
owner: "stadnyk"
reviewers: []
updated_at: "2026-12-18"
feature_size: "n/a (foundation)"
ticket: ""
---

# 0001 — Use Python 3.14 with aiogram 3 in long-polling mode, managed by uv

- **Status:** Accepted
- **Date:** 2026-12-18
- **Deciders:** stadnyk (owner), with Claude during the `survey` foundation session

## Context

habit-tracker is a greenfield Telegram habit bot. v1 is personal: one user, the owner. The success criterion is that the owner uses it daily for 3 months (`docs/idea-brief.md` §2, §7). The language and bot framework are the least reversible choices in the project, because changing them means a rewrite.

## Decision drivers

- Owner-required constraint: the product is a Telegram bot (idea brief §1, §5).
- v1 is personal. The simplest operation wins: no public URL, TLS or webhook infrastructure (idea brief §3, Q7).
- The owner chose Python during the foundation session.
- Later stats and charts (idea brief §5) benefit from Python's data tooling.

## Considered options

1. **Python + aiogram 3**: async Telegram framework with a large community.
2. **TypeScript (Node.js) + grammY**: same language as a possible future Telegram Mini App.
3. **Another language the owner knows** (Go, C#, …): offered, not chosen.

Delivery mode: **long polling** (the bot pulls updates) vs **webhook** (Telegram pushes to a public HTTPS URL).

## Decision outcome

**Chosen:** Python 3.14 + aiogram 3, long polling, with uv managing the project and dependencies (`pyproject.toml`). The owner chose Python. Long polling needs no public endpoint, which suits a personal bot. Python 3.14 provides `uuid.uuid7()` in the stdlib (see ADR-0003).

## Consequences

**Positive**
- Minimal infrastructure: the bot runs anywhere with outbound HTTPS.
- One language for bot logic, stats and future chart rendering.

**Negative**
- A future Telegram Mini App frontend would need a second language (JS/TS).
- Long polling allows only one running instance per bot token.

**Neutral**
- Switching to a webhook later is an aiogram configuration change plus hosting work, not a rewrite.

## Links

- Idea brief: [[../idea-brief.md]] §1, §5, §7
- Architecture map: [[../architecture-map.md]] §Stack
- Related ADR: [[0002-use-layered-domain-app-infra-bot-modules]], [[0003-use-sqlite-sqlalchemy-alembic]]
