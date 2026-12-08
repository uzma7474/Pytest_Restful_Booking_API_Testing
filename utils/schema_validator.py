import json
from pathlib import Path
from typing import Any

import requests
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource


class SchemaValidator:
    """
    Central JSON Schema validator for the framework.

    Schema files:
        schemas/

    Shared schema:
        schemas/definitions.json
    """

    SCHEMA_DIR = Path(__file__).parent.parent / "schemas"


#========================================================================================================================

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


#========================================================================================================================

    @classmethod
    def _create_registry(cls) -> Registry:
        """
        Create a registry containing only reusable schemas
        that have a valid $id.

        Important:
        A schema can legitimately have:
            "type": "array"

        so the top-level JSON object should not be assumed
        to have a particular shape merely because it is JSON.
        """

        registry = Registry()

        for schema_path in cls.SCHEMA_DIR.glob("*.json"):

            schema = cls._load_json(schema_path)

            # Ignore JSON documents that aren't schema objects.
            if not isinstance(schema, dict):
                continue

            schema_id = schema.get("$id")

            if not schema_id:
                continue

            registry = registry.with_resource(schema_id, Resource.from_contents(schema))

        return registry


#========================================================================================================================

    @classmethod
    def _normalize_schema_name(cls, schema_name: str) -> str:
        """
        Accept:

            booking_response_schema.json

        or:

            schemas/booking_response_schema.json
        """

        schema_name = schema_name.replace("\\", "/")

        schema_name = schema_name.rstrip("/")

        if "/" in schema_name:
            schema_name = schema_name.split("/")[-1]

        return schema_name



#========================================================================================================================

    @classmethod
    def validate_json(cls, response_json: Any, schema_name: str) -> None:
        """
        Validate JSON data against a schema.
        """

        schema_name = cls._normalize_schema_name(schema_name)

        schema_path = cls.SCHEMA_DIR / schema_name

        schema = cls._load_json(schema_path)

        if not isinstance(schema, dict):
            raise ValueError(
                f"Schema '{schema_name}' must contain " f"a JSON object at the root."
            )

        registry = cls._create_registry()

        # Give schemas without an explicit $id a stable ID.
        schema_id = schema.get("$id")

        if not schema_id:

            schema_id = "https://restful-booker.herokuapp.com/" f"schemas/{schema_name}"

            schema = dict(schema)
            schema["$id"] = schema_id

            registry = registry.with_resource(schema_id, Resource.from_contents(schema))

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


#========================================================================================================================

    @classmethod
    def validate_response(cls, response: requests.Response, schema_name: str) -> None:
        """
        Validate requests.Response against JSON schema.
        """

        try:
            response_json = response.json()

        except ValueError as exc:

            raise AssertionError(
                "API response is not valid JSON.\n" f"Response: {response.text}"
            ) from exc

        cls.validate_json(response_json, schema_name)



#========================================================================================================================

    @classmethod
    def validate(cls, response: requests.Response, schema_name: str) -> None:
        """
        Backward-compatible alias.

        Supports:

            SchemaValidator.validate(
                response,
                "create_booking_schema.json"
            )
        """

        cls.validate_response(response, schema_name)

    
#========================================================================================================================    
    
    @classmethod
    def is_valid(cls, response: requests.Response, schema_name: str) -> bool:
        """
        Returns True if response matches schema.
        """

        try:

            cls.validate_response(response, schema_name)

            return True

        except (AssertionError, ValidationError):

            return False




#========================================================================================================================

def validate_schema(response: requests.Response, schema_file: str) -> None:
    """
    Backward-compatible function.

    Supports:

        validate_schema(
            response,
            "schemas/create_booking_schema.json"
        )
    """

    SchemaValidator.validate_response(response, schema_file)


#========================================================================================================================
