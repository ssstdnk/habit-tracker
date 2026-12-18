---
status: current
mode: greenfield-bootstrap   # current (brownfield scan) | greenfield-bootstrap (target foundation)
updated_at: "2026-12-18"
reflects_commit: "801ffb9"
# machine-readable keys — greenfield: they encode the DECIDED toolchain; "" = not decided yet.
language: "python 3.14"
build_cmd: "uv sync"
test_cmd: "uv run pytest"
lint_cmd: "uv run ruff check ."
migration_tool: "alembic"
frontend: ""
---

# Architecture map — habit-tracker

> **Greenfield foundation.** No code exists yet. This map is the **target baseline** that
> `/sdd:scaffold` materializes and every feature builds into. Paths marked *(scaffold Sn)* are
> created by the scaffold task with that id (`docs/features/_scaffold/tasks.json`). Once the
> skeleton exists, re-run `survey` to turn this into a `mode: current` map with real anchors.
> Foundation chosen with the owner in guided-default mode on 2026-12-18. Intent comes from
> `docs/idea-brief.md`.

## Stack

- Language / runtime: Python 3.14 (stdlib `uuid.uuid7()` used for IDs). Project and dependencies managed with **uv** via `pyproject.toml` *(scaffold S1)*. → [ADR-0001](adr/0001-use-python-aiogram-long-polling.md)
- Frameworks:
  - **aiogram 3** (async Telegram Bot API framework), run in **long-polling** mode, so no public URL or TLS is needed.
  - **SQLAlchemy 2** (async ORM/Core) over **aiosqlite**.
  - **Alembic** for migrations.
  - **pydantic-settings** for configuration.
- Build / test / lint:
  - `uv sync` installs dependencies.
  - `uv run pytest` runs the tests (pytest + pytest-asyncio).
  - `uv run ruff check .` and `uv run ruff format --check .` lint and check formatting.
  - `uv run mypy src` checks types (the vet step).

## C4 — target baseline

```mermaid
C4Container
    title Target containers - habit-tracker v1 (personal)
    Person(owner, "Owner", "Single v1 user, tracks own habits")
    System_Ext(telegram, "Telegram Bot API", "Delivers messages and button callbacks")
    Container(bot, "habit-tracker bot process", "Python 3.14, aiogram 3", "Handlers, use cases, in-process reminder scheduler")
    ContainerDb(db, "habits.db", "SQLite via SQLAlchemy 2", "Users, habits, schedules, check-ins")
    Rel(owner, telegram, "Chats with the bot, taps yes/no buttons")
    Rel(bot, telegram, "Long-polls updates, sends reminders", "HTTPS")
    Rel(bot, db, "Reads and writes", "SQLAlchemy async")
```

A single process. The reminder scheduler is an asyncio task inside the bot process. Once a minute it queries the DB for due reminders and follow-ups, so nothing is lost when the process restarts. → [ADR-0002](adr/0002-use-layered-domain-app-infra-bot-modules.md)

## Module inventory

One package, `src/habit_tracker/`, split into layers. Dependencies point inward only: `bot → app → domain` and `infra → app/domain`. `domain` imports nothing from the other layers. → [ADR-0002](adr/0002-use-layered-domain-app-infra-bot-modules.md)

| Module | Path | Layer | Wired at | Responsibility |
|---|---|---|---|---|
| domain | `src/habit_tracker/domain/` *(S1)* | domain | — (pure) | Entities (habit, schedule, check-in), schedule rules (daily, N-per-week), stats calculations, domain exceptions. No I/O. |
| app | `src/habit_tracker/app/` *(S1)* | application | `__main__.py` *(S1)* | Use cases (add habit, record answer, build summary, find due reminders). Depends on repository protocols defined here. |
| infra | `src/habit_tracker/infra/` *(S1, S3)* | infrastructure | `__main__.py` *(S1)* | SQLAlchemy models + repositories, DB session factory, reminder scheduler loop, settings. |
| bot | `src/habit_tracker/bot/` *(S1)* | ports (inbound/outbound) | `__main__.py` *(S1)* | aiogram routers/handlers, keyboards, error middleware, message sender used by the scheduler. |
| entry point | `src/habit_tracker/__main__.py` *(S1)* | composition root | `uv run python -m habit_tracker` | Loads settings, builds DB engine, wires repositories → use cases → routers, starts polling + scheduler. |

## Conventions (the rules a new feature must match)

- **Module wiring / registration:** manual dependency injection in the composition root `src/habit_tracker/__main__.py` *(S1)*. Each feature adds an aiogram `Router` in `bot/` and includes it there. No DI framework.
- **Error handling:** domain errors subclass `HabitTrackerError` (`domain/errors.py` *(S1)*). One aiogram error middleware (`bot/middleware.py` *(S1)*) logs the exception and replies with a short user-friendly message. Unexpected errors are logged with traceback and never shown raw to the user.
- **IDs:** UUIDv7 generated in the app (`uuid.uuid7()`), stored as TEXT in SQLite. The Telegram user id is kept as a separate indexed column and is never used as the primary key.
- **Time:** all timestamps are stored as UTC. Each user has an IANA timezone (`zoneinfo`) used to turn local reminder times into UTC. Time is injected through a `Clock` protocol (`app/clock.py` *(S1)*) so tests can control it.
- **Persistence / DB access:** repository protocols live in `app/`; SQLAlchemy implementations live in `infra/db/` *(S3)*. The DB is used as plain storage: business rules stay in `domain`, not in triggers or constraints beyond FK/unique/not-null.
- **Migrations:** Alembic, `migrations/versions/NNNN_snake_case_name.py` *(S3)*, each with `upgrade()` and `downgrade()`. → [ADR-0003](adr/0003-use-sqlite-sqlalchemy-alembic.md)
- **Configuration:** `pydantic-settings` class in `infra/settings.py` *(S1)*, read from env and `.env`. `BOT_TOKEN`, `DATABASE_URL` (default `sqlite+aiosqlite:///./data/habits.db`), `LOG_LEVEL`. `.env` and `data/` are gitignored. A `.env.example` is committed.
- **Tests:** `tests/unit/` for `domain` + `app` (fakes for repositories, fixed `Clock`), and `tests/integration/` for repositories + migrations against a temporary SQLite file (a real dependency, not a mock). Uses pytest + pytest-asyncio. Smoke test `tests/test_smoke.py` *(S2)*.
- **Lint / types:** ruff (lint + format, config in `pyproject.toml`) and mypy in strict mode on `src/`.
- **Inter-module communication:** direct in-process calls through the layers. No events or brokers.
- **Logging:** stdlib `logging`, configured once in the entry point. No message content or tokens are logged.
- **CI:** GitHub Actions `.github/workflows/ci.yml` *(S4)* runs `uv sync`, then ruff check + format check, then mypy, then pytest.
- **UI / styling:** N/A. The UI is Telegram chat messages and inline keyboards.

## Datastores

| Store | Engine | Accessed via | Notes |
|---|---|---|---|
| `habits.db` | SQLite (file, `data/`) | SQLAlchemy 2 async + aiosqlite, repositories in `infra/db/` | Single writer (one process). Switching to PostgreSQL later changes `DATABASE_URL` + driver, not the domain. |

## Frontend / UI foundation

<!-- N/A: no frontend -->
N/A: no frontend. User interaction is Telegram messages and inline keyboards built in `bot/keyboards.py`. A possible future Telegram Mini App for charts is out of scope (see `docs/idea-brief.md` §5).

## Where things live / closest precedents

- A new bot command or conversation step → a router module in `src/habit_tracker/bot/` + a use case in `app/` + pure rules in `domain/`. No precedent exists yet; the first feature becomes it.
- A new scheduled behaviour (reminder, follow-up, re-prompt) → a due-check query in a repository + a use case called by the scheduler loop in `infra/scheduler.py`.
- A new table or column → an Alembic migration in `migrations/versions/` + a model in `infra/db/models.py`.

## Constraints & known tech-debt

- **The bot can only message users who started it first** (Telegram Bot API; idea brief §6 ledger). Reminders work only after `/start`.
- **Long polling + single process + SQLite = one running instance only.** Two instances would double-send reminders and contend for the DB. Fine for the v1 personal scope; revisit before public launch.
- **Hosting / deployment not decided** (idea brief §8). No Dockerfile or deploy target in the foundation. To be settled in `specify`/`design`. Docker is not installed on the owner's machine today.
- **Scheduler granularity is about one minute.** Reminders can arrive up to ~60 s late, which is acceptable for habit reminders.

## Reconciliation with the authored architecture doc

No authored architecture doc exists. This map is the current reference.
