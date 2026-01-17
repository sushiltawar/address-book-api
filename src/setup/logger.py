import logging
from .settings import settings


def setup_logging() -> None:
    """
    Configure application-wide logging settings.

    This function initializes the Python logging framework using
    configuration values defined in application settings.
    It should be called once during application startup.
    """

    logging.basicConfig(
        level=settings.LOG_LEVEL,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
