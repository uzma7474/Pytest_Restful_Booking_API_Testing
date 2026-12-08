import pytest


from assertions.booking_assertions import BookingAssertions
from models.booking_model import Booking
from utils.data_generator import DataGenerator


from utils.json_reader import JsonReader

from data.booking_data import valid_booking

from utils.schema_validator import (
    validate_schema,
    SchemaValidator
)


@pytest.mark.smoke
@pytest.mark.booking
def test_create_booking(booking_api):

    payload = valid_booking()

    response = booking_api.create_booking(payload)

    BookingAssertions.assert_create_booking_response(response)

    booking_id = BookingAssertions.assert_booking_id(response)

    assert booking_id > 0


# ================================= TEST CASES FOR CREATE BOOKING =========================================
@pytest.mark.smoke
@pytest.mark.booking
def test_create_booking(booking_api):

    payload = valid_booking()

    response = booking_api.create_booking(payload)

    assert response.status_code == 200

    response_body = response.json()

    assert "bookingid" in response_body
    assert "booking" in response_body

    assert response_body["booking"]["firstname"] == payload["firstname"]

    assert response_body["booking"]["lastname"] == payload["lastname"]


# ============================ JSON SCHEMA VALIDATION ============================
def test_create_booking_(booking_api):

    test_data = JsonReader.read_json("test_data.json")

    payload = test_data["booking"]["valid"]

    response = booking_api.create_booking(payload)

    assert response.status_code == 200


# ============================ Create Booking JSON SCHEMA VALIDATION ============================
def test_create_booking_schema(booking_api):

    payload = {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-09-10", "checkout": "2026-09-15"},
        "additionalneeds": "Breakfast",
    }

    response = booking_api.create_booking(payload)

    assert response.status_code == 200

   # validate_schema(response, "schemas/create_booking_schema.json")
   

    SchemaValidator.validate_response(
        response,
        "create_booking_schema.json"
    )


# ===============================================================================================================================

@pytest.mark.smoke
@pytest.mark.booking
def test_create_booking(booking_api):

    # Generate dynamic Pydantic model
    booking = DataGenerator.generate_booking()

    # Send API request
    response = booking_api.create_booking(booking)

    # Functional assertions
    BookingAssertions.assert_create_booking_response(response)

    # Contract validation
    SchemaValidator.validate_response(response, "create_booking_schema.json")

    # Validate returned data
    response_body = response.json()

    assert response_body["booking"]["firstname"] == booking.firstname

    assert response_body["booking"]["lastname"] == booking.lastname
