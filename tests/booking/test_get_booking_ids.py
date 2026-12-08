import pytest

from assertions.booking_assertions import BookingAssertions


#===============================================================================================================================

@pytest.mark.booking
def test_get_booking_ids(booking_api):

    response = booking_api.get_booking_ids()

    BookingAssertions.assert_booking_list(response)

#===============================================================================================================================

@pytest.mark.booking
def test_get_all_booking_ids(booking_api):

    response = booking_api.get_booking_ids()

    assert response.status_code == 200

    body = response.json()

    assert isinstance(body, list)

    for booking in body:

        assert "bookingid" in booking
