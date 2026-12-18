"""Shared fixtures: an isolated environment and a temporary SQLite database per test."""

from pathlib import Path

import pytest

FAKE_BOT_TOKEN = "123456:TEST-token-not-real"


@pytest.fixture
def database_url(tmp_path: Path) -> str:
    return f"sqlite+aiosqlite:///{(tmp_path / 'habits.db').as_posix()}"


@pytest.fixture
def app_env(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, database_url: str) -> dict[str, str]:
    """Environment for the app with a fake token, a temp DB and no stray .env from the repo."""
    monkeypatch.chdir(tmp_path)
    env = {"BOT_TOKEN": FAKE_BOT_TOKEN, "DATABASE_URL": database_url, "LOG_LEVEL": "WARNING"}
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    return env
