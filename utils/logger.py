import logging
import os
from pathlib import Path



class Logger:

    _configured = False

# ===============================================================================================================================

    @classmethod
    def configure(cls) -> None:
        """
        Configures framework-wide logging.
        """

        if cls._configured:
            return

        log_dir = Path(__file__).parent.parent / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)

        log_file = log_dir / "framework.log"

        formatter = logging.Formatter(
            fmt=("%(asctime)s | " "%(levelname)s | " "%(name)s | " "%(message)s"),
            datefmt="%Y-%m-%d %H:%M:%S",
        )

        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)

        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        root_logger = logging.getLogger()

        level_name = os.getenv("LOG_LEVEL", "INFO").upper()

        level = getattr(logging, level_name, logging.INFO)

        root_logger.setLevel(level)

        root_logger.addHandler(file_handler)
        root_logger.addHandler(console_handler)

        cls._configured = True



# ===============================================================================================================================

    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """
        Returns a configured logger instance.
        """

        cls.configure()

        return logging.getLogger(name)


# ===============================================================================================================================
