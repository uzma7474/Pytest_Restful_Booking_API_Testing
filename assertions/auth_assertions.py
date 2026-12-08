from typing import Optional

import requests

from assertions.common_assertions import CommonAssertions


class AuthAssertions:
    """
    Assertions specific to Restful Booker authentication APIs.
    """


#===============================================================================================================================

    @staticmethod
    def assert_token_created(response: requests.Response) -> None:
        """
        Validates successful authentication response.
        """

        CommonAssertions.assert_status_code(response, 200)

        CommonAssertions.assert_response_is_json(response)

        CommonAssertions.assert_json_key_exists(response, "token")

        token = response.json()["token"]

        assert isinstance(token, str), (
            f"Expected token to be string, " f"but received " f"{type(token).__name__}"
        )

        assert token.strip(), "Authentication token should not be empty."



#===============================================================================================================================

    @staticmethod
    def assert_invalid_credentials(response: requests.Response) -> None:
        """
        Validates invalid authentication response.

        Restful Booker commonly returns HTTP 200
        with a JSON reason for invalid credentials.
        """

        CommonAssertions.assert_status_code(response, 200)

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert "reason" in body, (
            f"Expected 'reason' in authentication "
            f"failure response.\n"
            f"Response: {body}"
        )

        assert body["reason"], "Authentication failure reason " "should not be empty."

        assert "token" not in body, (
            "Token should not be returned for " "invalid credentials."
        )


#===============================================================================================================================

    @staticmethod
    def assert_token_type(response: requests.Response) -> None:
        """
        Validates token data type.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert "token" in body, "Token is missing from response."

        assert isinstance(body["token"], str), "Authentication token must be a string."


#===============================================================================================================================

    @staticmethod
    def assert_auth_schema_fields(response: requests.Response) -> None:
        """
        Validates expected top-level authentication
        response structure.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert set(body.keys()) == {"token"}, (
            f"Expected response keys "
            f"{{'token'}}, "
            f"but received {set(body.keys())}"
        )


#===============================================================================================================================