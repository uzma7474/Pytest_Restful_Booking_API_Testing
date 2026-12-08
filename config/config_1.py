import os
from dotenv import load_dotenv

load_dotenv()


class Config:

    BASE_URL = os.getenv("BASE_URL", "https://restful-booker.herokuapp.com")

    AUTH_USERNAME = os.getenv("AUTH_USERNAME", "admin")

    AUTH_PASSWORD = os.getenv("AUTH_PASSWORD", "password123")

    ENVIRONMENT = os.getenv("ENVIRONMENT", "qa")


#===============================================================================================================================

import pytest

from api.auth_api import AuthAPI
from api.booking_api import BookingAPI

from models.auth_model import AuthRequest



#===============================================================================================================================

@pytest.fixture(scope="session")
def auth_api():
    return AuthAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())


#===============================================================================================================================

@pytest.fixture(scope="session")
def booking_api():
    return BookingAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())



#===============================================================================================================================

@pytest.fixture(scope="session")
def auth_token(auth_api):

    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    assert response.status_code == 200

    return response.json()["token"]


#===============================================================================================================================