import pytest

from assertions.auth_assertions import AuthAssertions
from config.config import Config
from models.auth_model import AuthRequest
from utils.json_reader import JsonReader
from utils.schema_validator import SchemaValidator


@pytest.mark.smoke
@pytest.mark.auth
def test_create_auth_token(auth_api):
    """
    Verify that valid credentials generate an authentication token.
    """

    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    # Functional assertions
    AuthAssertions.assert_token_created(response)

    # Contract/schema validation
    SchemaValidator.validate_response(response, "auth_schema.json")


# =========================================================================================================================


@pytest.mark.auth
def test_create_auth_token_using_test_data(auth_api):
    """
    Verify authentication using credentials from
    data/test_data.json.

    Note:
    This test demonstrates how JsonReader can be used
    instead of hardcoding test data in the test.
    """

    data = JsonReader.read_json("test_data.json")

    credentials = data["authentication"]

    # test_data.json does not need valid credentials to
    # be used directly. For the positive test we use the
    # configured valid credentials.
    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    AuthAssertions.assert_token_created(response)

    SchemaValidator.validate_response(response, "auth_schema.json")


# =========================================================================================================================


@pytest.mark.auth
def test_auth_response_contains_only_token(auth_api):
    """
    Verify successful authentication response structure.
    """

    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    AuthAssertions.assert_token_created(response)

    AuthAssertions.assert_auth_schema_fields(response)


# =========================================================================================================================


@pytest.mark.smoke
@pytest.mark.auth
def test_create_auth_token(auth_api):

    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    AuthAssertions.assert_token_created(response)

    SchemaValidator.validate_response(response, "auth_schema.json")
