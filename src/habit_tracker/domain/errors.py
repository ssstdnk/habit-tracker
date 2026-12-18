"""Domain exceptions. The bot's error middleware turns these into user-facing replies."""


class HabitTrackerError(Exception):
    """Base class for expected, user-explainable errors.

    The message (``str(error)``) is safe to show to the user.
    """
