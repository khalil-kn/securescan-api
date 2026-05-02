# core/logger.py

# This file configures logging ONCE for the entire application.
# Every other file just imports logger from here — they never
# configure logging themselves. One place, one configuration.

import logging
import sys

def setup_logger() -> logging.Logger:
    """
    Creates and configures the application logger.
    Returns a logger instance ready to use.
    """

    # Get or create a logger with this specific name
    # Using "securescan" means all logs are grouped under this name
    logger = logging.getLogger("securescan")

    # Set minimum level — DEBUG, INFO, WARNING, ERROR, CRITICAL
    # INFO means: record INFO and everything above it (WARNING, ERROR)
    # DEBUG messages will be ignored
    logger.setLevel(logging.INFO)

    # A handler decides WHERE logs go — console, file, external service
    # StreamHandler sends logs to the terminal (stdout)
    handler = logging.StreamHandler(sys.stdout)
    handler.setLevel(logging.INFO)

    # Formatter decides HOW each log line looks
    # %(asctime)s     → timestamp
    # %(levelname)s   → INFO / WARNING / ERROR
    # %(name)s        → which logger (securescan)
    # %(module)s      → which file
    # %(message)s     → the actual message you wrote
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    handler.setFormatter(formatter)

    # Avoid adding duplicate handlers if setup_logger() is called twice
    if not logger.handlers:
        logger.addHandler(handler)

    return logger


# Single shared instance — import this everywhere
logger = setup_logger()