---
status: Accepted
owner: "stadnyk"
reviewers: []
updated_at: "2026-12-18"
feature_size: "n/a (foundation)"
ticket: ""
---

# 0002 — Organise code as one package with domain / app / infra / bot layers and an in-process scheduler

- **Status:** Accepted
- **Date:** 2026-12-18
- **Deciders:** stadnyk (owner), with Claude during the `survey` foundation session

## Context

The bot's core value lies in schedule rules (daily, N-per-week), the "done?" follow-up with a re-prompt, and completion stats (idea brief §2). These rules have to be correct and testable without Telegram or a clock. Reminders also need a scheduler that does not lose state when the process restarts.

## Decision drivers

- Schedule and stats logic must be unit-testable without network or real time.
- The reliability of reminders directly affects the success criterion (idea brief §6 risks 1 and 3).
- v1 is small. Avoid frameworks or brokers that a single-process personal bot does not need.

## Considered options

1. **Layered single package** `src/habit_tracker/{domain,app,infra,bot}` with inward-only dependencies and manual DI in `__main__.py`.
2. **Flat structure** (handlers that call the DB directly): faster to start, but rules get tangled with Telegram and SQL.

Scheduler: **in-process asyncio loop that polls the DB every minute** vs **in-memory job scheduler** (e.g. APScheduler) that holds jobs in RAM.

## Decision outcome

**Chosen:** the layered single package, plus an in-process asyncio scheduler loop that reads due reminders and follow-ups from the DB once a minute. The layers keep the rules pure and testable. A DB-driven loop survives restarts and adds no dependencies.

## Consequences

**Positive**
- The domain can be tested with plain unit tests. Time comes in through a `Clock` protocol.
- Restarts lose no reminders, because the schedule state lives in the DB.

**Negative**
- More files and indirection than a flat bot script.
- Reminder delivery granularity is about one minute.

**Neutral**
- Running more than one process would need a lock or leader election in the scheduler (out of scope for v1).

## Links

- Idea brief: [[../idea-brief.md]] §2, §6
- Architecture map: [[../architecture-map.md]] §C4, §Module inventory, §Conventions
- Related ADR: [[0001-use-python-aiogram-long-polling]], [[0003-use-sqlite-sqlalchemy-alembic]]
