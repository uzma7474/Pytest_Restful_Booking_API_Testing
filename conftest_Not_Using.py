import pytest

from api.auth_api import AuthAPI
from api.booking_api_get_error import BookingAPI
from config.config import Config
from models.auth_model import AuthRequest


@pytest.fixture(scope="session")
def auth_api():

    return AuthAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())


@pytest.fixture(scope="session")
def booking_api():

    return BookingAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())


@pytest.fixture(scope="session")
def auth_token(auth_api):

    auth_request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(auth_request)

    assert response.status_code == 200

    return response.json()["token"]


#===========================================================================================================================

import pytest

from config.config_1 import Config
from api.auth_api import AuthAPI
from api.booking_api_get_error import BookingAPI


#===============================================================================================================================

@pytest.fixture(scope="session")
def auth_api():

    return AuthAPI(Config.BASE_URL)


#===============================================================================================================================

@pytest.fixture(scope="session")
def booking_api():

    return BookingAPI(Config.BASE_URL)



#===============================================================================================================================

@pytest.fixture(scope="session")
def auth_token(auth_api):

    response = auth_api.create_token(Config.AUTH_USERNAME, Config.AUTH_PASSWORD)

    assert response.status_code == 200

    return response.json()["token"]

#===============================================================================================================================