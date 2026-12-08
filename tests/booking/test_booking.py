import pytest

from assertions.booking_assertions import BookingAssertions



#========================================================================================================================

@pytest.mark.booking
def test_create_and_get_booking(booking_api, create_booking):

    booking_id = create_booking["booking_id"]

    response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_exists(response)



#========================================================================================================================

@pytest.mark.auth
@pytest.mark.booking
def test_update_booking(booking_api, booking_id, auth_token, updated_booking_payload):

    response = booking_api.update_booking(
        booking_id=booking_id, booking=updated_booking_payload, token=auth_token
    )

    BookingAssertions.assert_booking_response_status(response, 200)



#=======================================================================================================================

@pytest.mark.booking
def test_delete_booking(booking_api, auth_token, booking_for_cleanup):

    booking_id = booking_for_cleanup["booking_id"]

    response = booking_api.delete_booking(booking_id, auth_token)

    BookingAssertions.assert_booking_deleted(response)


#========================================================================================================================