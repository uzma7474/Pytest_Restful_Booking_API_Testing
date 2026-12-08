from datetime import date

import requests

from assertions.common_assertions import CommonAssertions


class BookingAssertions:
    """
    Assertions specific to Restful Booker booking APIs.
    """
#===============================================================================================================================

    @staticmethod
    def assert_booking_response_status( response: requests.Response, expected_status: int = 200  ) -> None:
        """
        Validates booking API status code.
        """

        CommonAssertions.assert_status_code(response, expected_status)


#===============================================================================================================================

    @staticmethod
    def assert_booking_response_structure(response: requests.Response) -> None:
        """
        Validates basic GET/PUT/PATCH booking response.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        required_fields = [
            "firstname",
            "lastname",
            "totalprice",
            "depositpaid",
            "bookingdates",
        ]

        for field in required_fields:

            assert field in body, (
                f"Required booking field "
                f"'{field}' is missing.\n"
                f"Response: {body}"
            )


#===============================================================================================================================

    @staticmethod
    def assert_booking_details( response: requests.Response, expected_booking: dict  ) -> None:
        """
        Compares booking response with expected booking data.
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        BookingAssertions.assert_booking_response_structure(response)

        assert body["firstname"] == expected_booking["firstname"], (
            f"Firstname mismatch. "
            f"Expected '{expected_booking['firstname']}', "
            f"received '{body['firstname']}'."
        )

        assert body["lastname"] == expected_booking["lastname"], (
            f"Lastname mismatch. "
            f"Expected '{expected_booking['lastname']}', "
            f"received '{body['lastname']}'."
        )

        assert body["totalprice"] == expected_booking["totalprice"], (
            f"Total price mismatch. "
            f"Expected '{expected_booking['totalprice']}', "
            f"received '{body['totalprice']}'."
        )

        assert body["depositpaid"] == expected_booking["depositpaid"], (
            f"Deposit paid mismatch. "
            f"Expected '{expected_booking['depositpaid']}', "
            f"received '{body['depositpaid']}'."
        )

        assert body["bookingdates"] == expected_booking["bookingdates"], (
            "Booking dates do not match.\n"
            f"Expected: {expected_booking['bookingdates']}\n"
            f"Actual: {body['bookingdates']}"
        )

        expected_additionalneeds = expected_booking.get("additionalneeds")

        if expected_additionalneeds is not None:

            assert body.get("additionalneeds") == expected_additionalneeds, (
                "Additional needs mismatch. "
                f"Expected '{expected_additionalneeds}', "
                f"received "
                f"'{body.get('additionalneeds')}'."
            )



#===============================================================================================================================

    @staticmethod
    def assert_create_booking_response(response: requests.Response) -> None:
        """
        Validates POST /booking response structure.
        """

        CommonAssertions.assert_status_code(response, 200)

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert "bookingid" in body, (
            f"'bookingid' missing from response.\n" f"Response: {body}"
        )

        assert "booking" in body, (
            f"'booking' missing from response.\n" f"Response: {body}"
        )

        assert isinstance(body["bookingid"], int), "bookingid must be an integer."

        assert body["bookingid"] > 0, "bookingid must be greater than zero."

        assert isinstance(body["booking"], dict), "'booking' must be a JSON object."

        BookingAssertions.assert_booking_response_structure_for_create(body["booking"])


#===============================================================================================================================

    @staticmethod
    def assert_booking_response_structure_for_create(booking: dict) -> None:
        """
        Validates booking object nested inside POST response.
        """

        required_fields = [
            "firstname",
            "lastname",
            "totalprice",
            "depositpaid",
            "bookingdates",
        ]

        for field in required_fields:

            assert field in booking, (
                f"Required field '{field}' "
                f"is missing from booking.\n"
                f"Booking: {booking}"
            )

        assert isinstance(booking["firstname"], str)

        assert isinstance(booking["lastname"], str)

        assert isinstance(booking["totalprice"], int)

        assert isinstance(booking["depositpaid"], bool)

        BookingAssertions.assert_booking_dates(booking["bookingdates"])


#===============================================================================================================================

    @staticmethod
    def assert_booking_id(response: requests.Response) -> int:
        """
        Extracts and validates booking ID from
        POST /booking response.

        Returns:
            int: booking ID
        """

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert "bookingid" in body, "bookingid does not exist in response."

        booking_id = body["bookingid"]

        assert isinstance(booking_id, int), "bookingid must be an integer."

        assert booking_id > 0, "bookingid must be greater than zero."

        return booking_id


#===============================================================================================================================

    @staticmethod
    def assert_booking_dates(booking_dates: dict) -> None:
        """
        Validates bookingdates structure.
        """

        assert isinstance(booking_dates, dict), "bookingdates must be an object."

        assert "checkin" in booking_dates, "checkin is missing."

        assert "checkout" in booking_dates, "checkout is missing."

        checkin = booking_dates["checkin"]
        checkout = booking_dates["checkout"]

        assert isinstance(checkin, str), "checkin must be a string."

        assert isinstance(checkout, str), "checkout must be a string."

        # Validate ISO date format
        try:

            checkin_date = date.fromisoformat(checkin)

            checkout_date = date.fromisoformat(checkout)

        except ValueError as exc:

            raise AssertionError(
                "Booking dates must use "
                "YYYY-MM-DD format.\n"
                f"checkin={checkin}, "
                f"checkout={checkout}"
            ) from exc

        assert checkout_date >= checkin_date, (
            f"Checkout date {checkout} cannot be " f"before checkin date {checkin}."
        )



#===============================================================================================================================

    @staticmethod
    def assert_booking_list(response: requests.Response) -> None:
        """
        Validates GET /booking response.
        """

        CommonAssertions.assert_status_code(response, 200)

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert isinstance(body, list), (
            f"Expected booking list to be a list, "
            f"but received "
            f"{type(body).__name__}."
        )

        for booking in body:

            assert isinstance(booking, dict), "Each booking ID entry must be an object."

            assert "bookingid" in booking, (
                f"bookingid missing from " f"booking entry: {booking}"
            )

            assert isinstance(booking["bookingid"], int), (
                f"bookingid should be integer, "
                f"received "
                f"{type(booking['bookingid']).__name__}"
            )

            assert booking["bookingid"] > 0, "bookingid must be greater than zero."


#===============================================================================================================================

    @staticmethod
    def assert_booking_exists(response: requests.Response) -> None:
        """
        Validates that a booking exists.
        """

        CommonAssertions.assert_status_code(response, 200)

        BookingAssertions.assert_booking_response_structure(response)


#===============================================================================================================================

    @staticmethod
    def assert_booking_not_found(response: requests.Response) -> None:
        """
        Validates booking not found response.
        """

        CommonAssertions.assert_status_code(response, 404)


#===============================================================================================================================

    @staticmethod
    def assert_booking_updated(
        response: requests.Response, expected_booking: dict
    ) -> None:
        """
        Validates successful PUT/PATCH booking response.
        """

        CommonAssertions.assert_status_code(response, 200)

        BookingAssertions.assert_booking_details(response, expected_booking)


#===============================================================================================================================

    @staticmethod
    def assert_partial_update(
        response: requests.Response, field: str, expected_value
    ) -> None:
        """
        Validates a PATCH operation for one field.
        """

        CommonAssertions.assert_status_code(response, 200)

        CommonAssertions.assert_response_is_json(response)

        body = response.json()

        assert field in body, (
            f"Expected updated field '{field}' "
            f"not found in response.\n"
            f"Response: {body}"
        )

        assert body[field] == expected_value, (
            f"Expected '{field}' to be "
            f"'{expected_value}', "
            f"but received '{body[field]}'."
        )



#===============================================================================================================================

    @staticmethod
    def assert_booking_deleted(response: requests.Response) -> None:
        """
        Validates successful DELETE operation.
        """

        CommonAssertions.assert_status_code(response, 201)


#===============================================================================================================================

    @staticmethod
    def assert_create_and_return_id(response: requests.Response) -> int:
        """
        Validates creation response and returns booking ID.
        """

        BookingAssertions.assert_create_booking_response(response)

        return BookingAssertions.assert_booking_id(response)


#===============================================================================================================================