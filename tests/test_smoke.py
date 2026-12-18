"""Skeleton smoke test: the app wires up and boots its --check path without Telegram."""

import os
import subprocess
import sys

from pydantic import SecretStr

from habit_tracker.__main__ import build_app, check
from habit_tracker.infra.settings import Settings
from tests.conftest import FAKE_BOT_TOKEN


async def test_app_wires_up(database_url: str) -> None:
    settings = Settings(bot_token=SecretStr(FAKE_BOT_TOKEN), database_url=database_url)

    app = build_app(settings)

    assert app.dispatcher is not None
    assert app.clock.now().tzinfo is not None
    await check(app)


def test_app_boots_with_check_flag(app_env: dict[str, str]) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "habit_tracker", "--check"],
        env={**os.environ, **app_env},
        capture_output=True,
        text=True,
        timeout=60,
    )

    assert result.returncode == 0, result.stderr
