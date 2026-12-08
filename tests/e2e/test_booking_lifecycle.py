import pytest

from assertions.booking_assertions import BookingAssertions
from utils.data_generator import generate_booking
from utils.schema_validator import SchemaValidator


@pytest.mark.e2e
@pytest.mark.booking
def test_booking_lifecycle(booking_api, auth_token):

    # ---------------------------------------------------------
    # 1. CREATE BOOKING
    # ---------------------------------------------------------

    payload = generate_booking()

    create_response = booking_api.create_booking(payload)

    BookingAssertions.assert_create_booking_response(create_response)

    SchemaValidator.validate_response(create_response, "create_booking_schema.json")

    booking_id = BookingAssertions.assert_booking_id(create_response)

    assert booking_id > 0

    # ---------------------------------------------------------
    # 2. GET BOOKING
    # ---------------------------------------------------------

    get_response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_exists(get_response)

    SchemaValidator.validate_response(get_response, "booking_response_schema.json")

    # ---------------------------------------------------------
    # 3. UPDATE BOOKING
    # ---------------------------------------------------------

    update_payload = generate_booking()

    update_response = booking_api.update_booking(
        booking_id=booking_id, booking=update_payload, token=auth_token
    )

    BookingAssertions.assert_booking_response_status(update_response, 200)

    SchemaValidator.validate_response(update_response, "booking_response_schema.json")

    # ---------------------------------------------------------
    # 4. VERIFY UPDATE
    # ---------------------------------------------------------

    verify_response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_exists(verify_response)

    body = verify_response.json()

    assert body["firstname"] == update_payload["firstname"]

    assert body["lastname"] == update_payload["lastname"]

    # ---------------------------------------------------------
    # 5. PARTIAL UPDATE
    # ---------------------------------------------------------

    patch_payload = {"firstname": "PartialUpdate"}

    patch_response = booking_api.partial_update_booking(
        booking_id=booking_id, payload=patch_payload, token=auth_token
    )

    BookingAssertions.assert_partial_update(
        patch_response, "firstname", "PartialUpdate"
    )

    # ---------------------------------------------------------
    # 6. DELETE
    # ---------------------------------------------------------

    delete_response = booking_api.delete_booking(booking_id, auth_token)

    BookingAssertions.assert_booking_deleted(delete_response)

    # ---------------------------------------------------------
    # 7. VERIFY DELETION
    # ---------------------------------------------------------

    final_response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_not_found(final_response)
