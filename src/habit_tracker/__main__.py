"""Composition root: wire settings -> database -> use cases -> routers, then run the bot.

Run with ``uv run python -m habit_tracker``. ``--check`` wires everything and exits
without contacting Telegram (used by the skeleton smoke test).
"""

import argparse
import asyncio
import logging
from dataclasses import dataclass

from aiogram import Bot, Dispatcher
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, async_sessionmaker

from habit_tracker.app.clock import Clock, SystemClock
from habit_tracker.bot.middleware import ErrorMiddleware
from habit_tracker.infra.db.engine import create_engine, create_session_factory
from habit_tracker.infra.settings import Settings

logger = logging.getLogger("habit_tracker")


@dataclass(frozen=True)
class App:
    bot: Bot
    dispatcher: Dispatcher
    engine: AsyncEngine
    session_factory: async_sessionmaker[AsyncSession]
    clock: Clock


def build_app(settings: Settings) -> App:
    engine = create_engine(settings.database_url)
    session_factory = create_session_factory(engine)
    clock = SystemClock()

    bot = Bot(token=settings.bot_token.get_secret_value())
    dispatcher = Dispatcher()
    dispatcher.update.outer_middleware(ErrorMiddleware())
    # Feature routers are included here, e.g. dispatcher.include_router(habits.router)

    return App(
        bot=bot,
        dispatcher=dispatcher,
        engine=engine,
        session_factory=session_factory,
        clock=clock,
    )


async def run(app: App) -> None:
    try:
        logger.info("Starting long polling")
        await app.dispatcher.start_polling(app.bot)
    finally:
        await app.bot.session.close()
        await app.engine.dispose()


async def check(app: App) -> None:
    await app.bot.session.close()
    await app.engine.dispose()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="habit_tracker")
    parser.add_argument(
        "--check", action="store_true", help="wire the app and exit without contacting Telegram"
    )
    args = parser.parse_args(argv)

    settings = Settings()
    logging.basicConfig(
        level=settings.log_level.upper(),
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    app = build_app(settings)

    if args.check:
        asyncio.run(check(app))
        logger.info("Wiring check passed")
        return 0

    asyncio.run(run(app))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
