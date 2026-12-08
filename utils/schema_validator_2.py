import json
from pathlib import Path
from typing import Any

import requests
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource


class SchemaValidator:
    """
    JSON Schema validator for API responses.

    Supports schemas that reference the shared:
        schemas/definitions.json
    """

    SCHEMA_DIR = Path(__file__).parent.parent / "schemas"



#================================================================================================================================
    @classmethod
    def _load_json(cls, file_path: Path) -> Any:
        """
        Load JSON from a file.
        """

        if not file_path.exists():
            raise FileNotFoundError(f"Schema file not found: {file_path}")

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                return json.load(file)

        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in file: {file_path}") from exc


#==============================================================================================================================

    @classmethod
    def _create_registry(cls) -> Registry:
        """
        Create a schema registry containing shared definitions.
        """

        definitions_path = cls.SCHEMA_DIR / "definitions.json"

        definitions_schema = cls._load_json(definitions_path)

        definitions_id = definitions_schema.get("$id")

        if not definitions_id:
            raise ValueError("definitions.json must contain a '$id' property.")

        resource = Resource.from_contents(definitions_schema)

        return Registry().with_resource(definitions_id, resource)



#==============================================================================================================================

    @classmethod
    def validate_json(cls, response_json: Any, schema_name: str) -> None:
        """
        Validate a Python JSON object against a schema.
        """

        schema_path = cls.SCHEMA_DIR / schema_name

        schema = cls._load_json(schema_path)

        registry = cls._create_registry()

        validator = Draft202012Validator(schema, registry=registry)

        try:
            validator.validate(response_json)

        except ValidationError as exc:
            path = (
                " -> ".join(str(item) for item in exc.absolute_path)
                if exc.absolute_path
                else "<root>"
            )

            raise AssertionError(
                "JSON Schema validation failed.\n"
                f"Schema : {schema_name}\n"
                f"Path   : {path}\n"
                f"Message: {exc.message}"
            ) from exc



#==============================================================================================================================

    @classmethod
    def validate_response(cls, response: requests.Response, schema_name: str) -> None:
        """
        Validate requests.Response against a JSON schema.
        """

        try:
            response_json = response.json()

        except ValueError as exc:
            raise AssertionError(
                "Response is not valid JSON.\n" f"Response: {response.text}"
            ) from exc

        cls.validate_json(response_json, schema_name)



#==============================================================================================================================

    @classmethod
    def is_valid(cls, response: requests.Response, schema_name: str) -> bool:
        """
        Return True/False instead of raising AssertionError.
        """

        try:
            cls.validate_response(response, schema_name)
            return True

        except (AssertionError, ValidationError):
            return False


#==============================================================================================================================

# ------------------------------------------------------------------
# Backward-compatible module-level function
# ------------------------------------------------------------------


def validate_schema(response: requests.Response, schema_file: str) -> None:
    """
    Backward-compatible wrapper.

    Existing tests can continue using:

        validate_schema(
            response,
            "booking_response_schema.json"
        )
    """

    SchemaValidator.validate_response(response, schema_file)


#==============================================================================================================================