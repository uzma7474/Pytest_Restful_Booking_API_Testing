import pytest

from config.config import Config
from models.auth_model import AuthRequest



#===========================================================================================================================

# This file handles:

# authentication request
# authentication token
# reusable authenticated headers

# It uses the existing:

# models/auth_model.py
# config/config.py
# api/auth_api.py


#===========================================================================================================================

@pytest.fixture(scope="session")
def auth_request() -> AuthRequest:
    """
    Creates a valid authentication request model.
    """

    return AuthRequest(username=Config.get_username(), password=Config.get_password())




#===========================================================================================================================

@pytest.fixture(scope="session")
def auth_token(auth_api, auth_request) -> str:
    """
    Creates an authentication token once per test session.

    The token is then reused by authenticated
    PUT, PATCH and DELETE operations.
    """

    response = auth_api.create_token(auth_request)

    assert response.status_code == 200, (
        "Authentication failed.\n"
        f"Status: {response.status_code}\n"
        f"Response: {response.text}"
    )

    response_body = response.json()

    assert "token" in response_body, (
        "Authentication response does not "
        "contain a token.\n"
        f"Response: {response_body}"
    )

    token = response_body["token"]

    assert isinstance(token, str), "Authentication token must be a string."

    assert token.strip(), "Authentication token must not be empty."

    return token


#===========================================================================================================================

@pytest.fixture
def auth_headers(auth_token) -> dict:
    """
    Returns headers required for authenticated
    booking operations.
    """

    return {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Cookie": f"token={auth_token}",
    }


#===========================================================================================================================