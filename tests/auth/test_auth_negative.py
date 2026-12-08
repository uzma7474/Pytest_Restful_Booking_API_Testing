import pytest

from assertions.auth_assertions import AuthAssertions
from utils.json_reader import JsonReader



#===========================================================================================================================

AUTH_TEST_DATA = JsonReader.read_json("test_data.json")["authentication"]

#===========================================================================================================================

@pytest.mark.negative
@pytest.mark.auth
def test_invalid_username(auth_api):

    credentials = AUTH_TEST_DATA["invalid_username"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#===========================================================================================================================


@pytest.mark.negative
@pytest.mark.auth
def test_invalid_password(auth_api):

    credentials = AUTH_TEST_DATA["invalid_password"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#============================================================================================================================


@pytest.mark.negative
@pytest.mark.auth
def test_invalid_username_and_password(auth_api):

    credentials = AUTH_TEST_DATA["invalid_credentials"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#===========================================================================================================================


@pytest.mark.negative
@pytest.mark.auth
def test_empty_username(auth_api):

    credentials = AUTH_TEST_DATA["empty_username"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#============================================================================================================================


@pytest.mark.negative
@pytest.mark.auth
def test_empty_password(auth_api):

    credentials = AUTH_TEST_DATA["empty_password"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#============================================================================================================================


@pytest.mark.negative
@pytest.mark.auth
def test_empty_username_and_password(auth_api):

    credentials = AUTH_TEST_DATA["empty_credentials"]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#============================================================================================================================



@pytest.mark.negative
@pytest.mark.auth
@pytest.mark.parametrize(
    "test_case",
    [
        pytest.param("invalid_username", id="invalid-username"),
        pytest.param("invalid_password", id="invalid-password"),
        pytest.param("invalid_credentials", id="invalid-username-and-password"),
        pytest.param("empty_username", id="empty-username"),
        pytest.param("empty_password", id="empty-password"),
        pytest.param("empty_credentials", id="empty-username-and-password"),
    ],
)
def test_invalid_authentication(auth_api, test_case):

    credentials = AUTH_TEST_DATA[test_case]

    response = auth_api.create_token(credentials)

    AuthAssertions.assert_invalid_credentials(response)


#============================================================================================================================