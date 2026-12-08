import pytest


@pytest.mark.booking
@pytest.mark.auth
def test_partial_update_booking(booking_api, auth_token):

    booking_id = 1

    payload = {"firstname": "UpdatedName"}

    response = booking_api.partial_update_booking(booking_id, payload, auth_token)

    assert response.status_code == 200

    body = response.json()

    assert body["firstname"] == "UpdatedName"
