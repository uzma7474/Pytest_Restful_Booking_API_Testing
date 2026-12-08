import pytest

from assertions.auth_assertions import AuthAssertions
from config.config import Config
from models.auth_model import AuthRequest
from data.auth_data import invalid_credentials



#===============================================================================================================================


@pytest.mark.smoke
@pytest.mark.auth
def test_create_token(auth_api):

    request = AuthRequest(
        username=Config.get_username(), password=Config.get_password()
    )

    response = auth_api.create_token(request)

    AuthAssertions.assert_token_created(response)


#============================ Negative authentication test ============================================


@pytest.mark.negative
@pytest.mark.auth
def test_invalid_credentials(auth_api):

    credentials = invalid_credentials()

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#===============================================================================================================================