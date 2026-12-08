import json
from pathlib import Path

from typing import Any


class JsonReader:
    """
    Utility for reading JSON test data.
    """

    DATA_DIR = Path(__file__).parent.parent / "data"


# ===============================================================================================================================

    @classmethod
    def read_json(cls, file_name: str) -> dict[str, Any] | list[Any]:
        """
        Reads a JSON file from the data directory.
        """

        file_path = cls.DATA_DIR / file_name

        if not file_path.exists():
            raise FileNotFoundError(f"JSON file not found: {file_path}")

        try:

            with open(file_path, "r", encoding="utf-8") as file:

                return json.load(file)

        except json.JSONDecodeError as exc:

            raise ValueError(f"Invalid JSON in file: {file_path}") from exc



# ===============================================================================================================================

    @classmethod
    def get_value(cls, file_name: str, path: str) -> Any:
        """
        Gets a nested JSON value using dot notation.

        Example:

            booking.valid.firstname

        """

        data = cls.read_json(file_name)

        current_value = data

        for key in path.split("."):

            if not isinstance(current_value, dict):
                raise KeyError(
                    f"Cannot navigate path '{path}'. " f"'{key}' is not available."
                )

            if key not in current_value:
                raise KeyError(f"Key '{key}' not found " f"in path '{path}'.")

            current_value = current_value[key]

        return current_value






# ===============================================================================================================================
# ===============================================================================================================================

class JsonReader_Not_Using:

    @staticmethod
    def read_json(file_name):

        file_path = Path(__file__).parent.parent / "data" / file_name

        with open(file_path, "r", encoding="utf-8") as file:

            return json.load(file)


# ===============================================================================================================================
