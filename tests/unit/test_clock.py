from datetime import UTC

from habit_tracker.app.clock import SystemClock


def test_system_clock_returns_aware_utc_time() -> None:
    now = SystemClock().now()

    assert now.tzinfo is UTC
