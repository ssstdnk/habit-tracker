# habit-tracker

Personal Telegram habit tracker bot. Python 3.14, aiogram 3 (long polling), SQLite via async
SQLAlchemy 2, Alembic. Architecture: [docs/architecture-map.md](docs/architecture-map.md);
decisions: [docs/adr/](docs/adr/); plan: [docs/roadmap.md](docs/roadmap.md).

## Commands

| What | Command |
|---|---|
| Install / sync deps | `uv sync` |
| Run the bot | `uv run python -m habit_tracker` (needs `.env`, copy from `.env.example`) |
| Wiring check (no Telegram) | `uv run python -m habit_tracker --check` |
| Tests | `uv run pytest` |
| Lint | `uv run ruff check .` |
| Format | `uv run ruff format .` (CI runs `--check`) |
| Types | `uv run mypy src` (strict) |
| Migrate | `uv run alembic upgrade head` / `uv run alembic downgrade -1` |
| New migration | `uv run alembic revision -m "<snake_case_name>" --rev-id NNNN` |

## Layers (src/habit_tracker/)

Dependencies point inward only: `bot -> app -> domain`, `infra -> app/domain`.

- `domain/`: pure rules (habits, schedules daily / N-per-week, stats). No I/O, no imports from
  other layers.
- `app/`: use cases, plus the protocols (ports) they need: repositories, `Clock`.
- `infra/`: settings, SQLAlchemy models + repositories (`infra/db/`), the reminder scheduler.
- `bot/`: aiogram routers, keyboards, `ErrorMiddleware`.
- `__main__.py`: the composition root. Manual DI; new routers are included here.

## Conventions

- **IDs:** UUIDv7 from `uuid.uuid7()`, stored as TEXT. The Telegram user id is a separate column,
  never the PK.
- **Time:** store UTC only; convert through the user's IANA timezone (`zoneinfo`). Never call
  `datetime.now()` in domain/app code; inject `Clock`.
- **Errors:** raise `HabitTrackerError` subclasses for user-explainable failures. Their message is
  shown to the user by `bot/middleware.py`. Everything else is logged and answered generically.
- **Config:** `infra/settings.py` (pydantic-settings) from env / `.env`. Never commit `.env`;
  never log tokens or message contents.
- **DB:** business rules live in `domain`, not in the DB. Repository protocols in `app/`,
  implementations in `infra/db/`.
- **Migrations:** `migrations/versions/NNNN_snake_case_name.py`. Each has `upgrade()` and
  `downgrade()`. Batch mode is on for SQLite.
- **Tests:** `tests/unit/` (domain + app with fakes and a fixed Clock), `tests/integration/`
  (real temp SQLite). `tests/test_smoke.py` is the skeleton smoke test and must stay green.
- **Single instance:** long polling + SQLite + in-process scheduler means only one bot process
  may run at a time (ADR-0002).
