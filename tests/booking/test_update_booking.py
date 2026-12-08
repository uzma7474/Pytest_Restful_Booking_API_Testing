import pytest

from assertions.booking_assertions import BookingAssertions



@pytest.mark.booking
@pytest.mark.auth
def test_update_booking(booking_api, auth_token):

    booking_id = 1

    payload = {
        "firstname": "James",
        "lastname": "Brown",
        "totalprice": 500,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-09-10", "checkout": "2026-09-20"},
        "additionalneeds": "Lunch",
    }

    response = booking_api.update_booking(booking_id, payload, auth_token)

    assert response.status_code == 200

    body = response.json()

    assert body["firstname"] == "James"
    assert body["lastname"] == "Brown"
    assert body["totalprice"] == 500


# ========================================================================================================================



@pytest.mark.auth
@pytest.mark.booking
def test_update_booking(booking_api, booking_id, auth_token, updated_booking_payload):

    response = booking_api.update_booking(
        booking_id=booking_id, booking=updated_booking_payload, token=auth_token
    )

    BookingAssertions.assert_booking_response_status(response, 200)


# ========================================================================================================================
