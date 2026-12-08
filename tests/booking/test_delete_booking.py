import pytest

from assertions.booking_assertions import BookingAssertions
from utils.data_generator import DataGenerator


#========================================================================================================================

@pytest.mark.booking
@pytest.mark.auth
def test_delete_booking(booking_api, auth_token):

    create_payload = {
        "firstname": "Delete",
        "lastname": "Test",
        "totalprice": 100,
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-09-10", "checkout": "2026-09-12"},
        "additionalneeds": "Breakfast",
    }

    create_response = booking_api.create_booking(create_payload)

    assert create_response.status_code == 200

    booking_id = create_response.json()["bookingid"]

    delete_response = booking_api.delete_booking(booking_id, auth_token)

    assert delete_response.status_code == 201






#========================================================================================================================

@pytest.mark.e2e
def test_create_and_delete_booking(booking_api, auth_token):

    # Create
    booking = DataGenerator.generate_booking()

    create_response = booking_api.create_booking(booking)

    booking_id = BookingAssertions.assert_create_and_return_id(create_response)

    # Verify created booking
    get_response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_exists(get_response)

    # Delete
    delete_response = booking_api.delete_booking(booking_id, auth_token)

    BookingAssertions.assert_booking_deleted(delete_response)

    # Verify deletion
    final_response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_not_found(final_response)


#========================================================================================================================