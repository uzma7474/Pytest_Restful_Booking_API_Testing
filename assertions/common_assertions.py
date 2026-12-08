import json
from typing import Any, Optional

import requests


class CommonAssertions:
    """
    Generic API assertions reusable across all API modules.
    """

#===============================================================================================================================

    @staticmethod
    def assert_status_code( response: requests.Response, expected_status_code: int ) -> None:
        """
        Verifies HTTP status code.
        """

        actual_status_code = response.status_code

        assert actual_status_code == expected_status_code, (
            f"Expected status code "
            f"{expected_status_code}, "
            f"but received {actual_status_code}.\n"
            f"Response: {response.text}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_status_code_in( response: requests.Response, expected_status_codes: list[int]  ) -> None:
        """
        Verifies response status belongs to an allowed list.
        """

        actual_status_code = response.status_code

        assert actual_status_code in expected_status_codes, (
            f"Expected status code to be one of "
            f"{expected_status_codes}, "
            f"but received {actual_status_code}.\n"
            f"Response: {response.text}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_success_status_code(response: requests.Response) -> None:
        """
        Verifies that the response is a successful HTTP response.
        """

        assert 200 <= response.status_code < 300, (
            f"Expected successful response, "
            f"but received status "
            f"{response.status_code}.\n"
            f"Response: {response.text}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_content_type( response: requests.Response, expected_content_type: str  ) -> None:
        """
        Verifies response Content-Type.

        Handles values such as:
            application/json
            application/xml
        """

        actual_content_type = response.headers.get("Content-Type", "").lower()

        expected_content_type = expected_content_type.lower()

        assert expected_content_type in actual_content_type, (
            f"Expected Content-Type containing "
            f"'{expected_content_type}', "
            f"but received '{actual_content_type}'"
        )


#===============================================================================================================================

    @staticmethod
    def assert_header_exists(response: requests.Response, header_name: str) -> None:
        """
        Verifies that a response header exists.
        """

        assert header_name in response.headers, (
            f"Expected response header "
            f"'{header_name}' to exist.\n"
            f"Available headers: "
            f"{dict(response.headers)}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_header_value( response: requests.Response, header_name: str, expected_value: str  ) -> None:
        """
        Verifies a specific response header value.
        """

        actual_value = response.headers.get(header_name)

        assert actual_value == expected_value, (
            f"Expected header '{header_name}' "
            f"to have value '{expected_value}', "
            f"but received '{actual_value}'"
        )


#===============================================================================================================================

    @staticmethod
    def assert_response_is_json(response: requests.Response) -> None:
        """
        Verifies that response body is valid JSON.
        """

        try:
            response.json()
        except (ValueError, json.JSONDecodeError) as exc:
            raise AssertionError(
                "Response is not valid JSON.\n" f"Response body: {response.text}"
            ) from exc



#===============================================================================================================================

    @staticmethod
    def assert_json_key_exists(response: requests.Response, key: str) -> None:
        """
        Verifies a top-level JSON key exists.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert key in body, (
            f"Expected JSON key '{key}' " f"to exist.\n" f"Response: {body}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_json_value( response: requests.Response, key: str, expected_value: Any  ) -> None:
        """
        Verifies a top-level JSON value.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert key in body, f"JSON key '{key}' does not exist.\n" f"Response: {body}"

        actual_value = body[key]

        assert actual_value == expected_value, (
            f"Expected '{key}' to be "
            f"'{expected_value}', "
            f"but received '{actual_value}'.\n"
            f"Response: {body}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_json_key_not_exists(response: requests.Response, key: str) -> None:
        """
        Verifies a top-level JSON key does not exist.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert key not in body, (
            f"JSON key '{key}' should not exist.\n" f"Response: {body}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_response_contains_text( response: requests.Response, expected_text: str  ) -> None:
        """
        Verifies that response body contains expected text.
        """

        assert expected_text in response.text, (
            f"Expected response to contain "
            f"'{expected_text}', "
            f"but it was not found.\n"
            f"Response: {response.text}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_response_not_contains_text(  response: requests.Response, unexpected_text: str  ) -> None:
        """
        Verifies that response body does not contain text.
        """

        assert unexpected_text not in response.text, (
            f"Response unexpectedly contains "
            f"'{unexpected_text}'.\n"
            f"Response: {response.text}"
        )


#===============================================================================================================================

    @staticmethod
    def assert_response_time( response: requests.Response, max_response_time: float  ) -> None:
        """
        Verifies response time does not exceed threshold.

        max_response_time is measured in seconds.
        """

        elapsed_seconds = response.elapsed.total_seconds()

        assert elapsed_seconds <= max_response_time, (
            f"Expected response time <= "
            f"{max_response_time}s, "
            f"but actual response time was "
            f"{elapsed_seconds:.3f}s"
        )


#===============================================================================================================================

    @staticmethod
    def assert_json_path_value( response: requests.Response, path: str, expected_value: Any  ) -> None:
        """
        Verifies a nested JSON value using dot notation.

        Example:

            path = "booking.firstname"
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        actual_value = body

        for field in path.split("."):

            if not isinstance(actual_value, dict):
                raise AssertionError(
                    f"Cannot navigate JSON path '{path}'. "
                    f"'{field}' is not available."
                )

            if field not in actual_value:
                raise AssertionError(
                    f"JSON path '{path}' does not exist.\n" f"Response: {body}"
                )

            actual_value = actual_value[field]

        assert actual_value == expected_value, (
            f"Expected JSON path '{path}' "
            f"to equal '{expected_value}', "
            f"but received '{actual_value}'."
        )


#===============================================================================================================================