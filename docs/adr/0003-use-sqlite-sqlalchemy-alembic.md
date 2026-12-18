---
status: Accepted
owner: "stadnyk"
reviewers: []
updated_at: "2026-12-18"
feature_size: "n/a (foundation)"
ticket: ""
---

# 0003 — Persist data in SQLite through async SQLAlchemy 2 with Alembic migrations, UUIDv7 IDs and UTC time

- **Status:** Accepted
- **Date:** 2026-12-18
- **Deciders:** stadnyk (owner), with Claude during the `survey` foundation session

## Context

The bot stores habits, schedules and check-in history. History is needed for stats now and charts later (idea brief §5). v1 has one user. A public launch may come later and may need multiple users and a server database (idea brief §3, §8).

## Decision drivers

- v1 is personal. No database server to install or operate. Docker is not available locally today.
- Do not block a later public launch. The domain must not depend on the DB engine.
- Reversible schema changes.

## Considered options

1. **SQLite + SQLAlchemy 2 (async, aiosqlite) + Alembic**: a single file and zero operations; can be swapped for PostgreSQL by changing `DATABASE_URL` and the driver.
2. **PostgreSQL + SQLAlchemy 2 + Alembic**: ready for public scale, but needs a running server and operational work now.

## Decision outcome

**Chosen:** option 1. SQLite fits a single-user v1 with no operational cost. SQLAlchemy plus repositories behind protocols keep a PostgreSQL move cheap. Further conventions:
- IDs are app-generated UUIDv7 (`uuid.uuid7()`), stored as TEXT. The Telegram user id is a separate indexed column.
- All timestamps are stored as UTC. Each user has an IANA timezone.
- Alembic migrations each define `upgrade()` and `downgrade()`.

## Consequences

**Positive**
- Nothing to operate. Backup means copying one file.
- IDs and time handling are already ready for multiple users.

**Negative**
- One writer process only (see ADR-0002). Not suitable for horizontal scaling.
- SQLite type and ALTER limitations: some Alembic migrations need batch mode.

**Neutral**
- Moving to PostgreSQL later requires a one-off data copy and a CI run against PostgreSQL.

## Links

- Idea brief: [[../idea-brief.md]] §3, §5, §8
- Architecture map: [[../architecture-map.md]] §Datastores, §Conventions
- Related ADR: [[0001-use-python-aiogram-long-polling]], [[0002-use-layered-domain-app-infra-bot-modules]]
