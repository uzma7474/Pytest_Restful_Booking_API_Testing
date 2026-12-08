import pytest

from assertions.booking_assertions import (
    BookingAssertions
)
from utils.schema_validator import (
    SchemaValidator
)


@pytest.mark.smoke
@pytest.mark.booking
def test_get_booking(
    booking_api
):

    response = booking_api.get_booking(
        booking_id=1
    )

    BookingAssertions.assert_booking_exists(
        response
    )

    SchemaValidator.validate_response(
        response,
        "booking_response_schema.json"
    )

#========================================================================================================================

# @pytest.mark.smoke
# @pytest.mark.booking
# def test_get_booking(booking_api):

#     response = booking_api.get_booking(1)

#     BookingAssertions.assert_booking_exists( response )


#========================================================================================================================

# @pytest.mark.smoke
# @pytest.mark.booking
# def test_get_booking( booking_api ):

#     response = booking_api.get_booking(
#         booking_id=1
#     )

#     BookingAssertions.assert_booking_exists(  response )

#     SchemaValidator.validate_response( response, "booking_response_schema.json" )




#========================================================================================================================

# @pytest.mark.smoke
# @pytest.mark.booking
# def test_get_booking(booking_api):

#     response = booking_api.get_booking(1)

#     assert response.status_code == 200

#     body = response.json()

#     assert "firstname" in body
#     assert "lastname" in body
#     assert "totalprice" in body
#     assert "depositpaid" in body
#     assert "bookingdates" in body



#========================================================================================================================

    
# def test_get_booking_schema(booking_api):

#     response = booking_api.get_booking(1)

#     assert response.status_code == 200

#     validate_schema(
#         response,
#         "schemas/booking_response_schema.json"
#     )  
    
    
# def test_get_booking(booking_api):

#     booking = booking_api.get_booking(1)

#     assert booking.firstname
#     assert booking.lastname
#     assert booking.totalprice >= 0    
    
# def test_get_booking_schema(booking_api):

#     response = booking_api.get_booking(1)

#     assert response.status_code == 200

#     SchemaValidator_2.validate(
#         response,
#         "booking_response_schema.json"
#     )    