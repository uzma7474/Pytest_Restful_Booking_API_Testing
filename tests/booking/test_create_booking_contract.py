from assertions.booking_assertions import BookingAssertions
from data.booking_data import valid_booking
from utils.schema_validator import SchemaValidator


def test_create_booking_contract(booking_api):

    payload = valid_booking()

    response = booking_api.create_booking(payload)

    # HTTP/API assertions
    BookingAssertions.assert_create_booking_response(response)

    # JSON Schema validation
    SchemaValidator.validate(response, "create_booking_schema.json")
