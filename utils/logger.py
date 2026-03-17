"""
Logger utility.

Provides structured logging for debugging failures.
Helps understand request/response flow.
"""

import logging


def get_logger():

    logger = logging.getLogger("API_TEST")

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        console_handler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

    return logger
