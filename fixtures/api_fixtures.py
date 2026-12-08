import pytest

from api.auth_api import AuthAPI
from api.booking_api import BookingAPI
from config.config import Config


#===========================================================================================================================


# This file creates the reusable AuthAPI and BookingAPI clients.

# It uses the existing:

# config/config.py
# api/auth_api.py
# api/booking_api.py



#===========================================================================================================================

@pytest.fixture(scope="session")
def auth_api() -> AuthAPI:
    """
    Creates a session-scoped AuthAPI client.

    The same API client is reused throughout
    the test session.
    """

    return AuthAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())



#===========================================================================================================================

@pytest.fixture(scope="session")
def booking_api() -> BookingAPI:
    """
    Creates a session-scoped BookingAPI client.

    The same API client is reused throughout
    the test session.
    """

    return BookingAPI(base_url=Config.get_base_url(), timeout=Config.get_timeout())


#===========================================================================================================================