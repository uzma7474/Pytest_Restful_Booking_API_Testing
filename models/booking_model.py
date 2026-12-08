from pydantic import BaseModel, ConfigDict, Field, field_validator

from models.booking_dates_model import BookingDates


class Booking(BaseModel):
    """
    Request/response model for a booking.
    """

    model_config = ConfigDict(extra="forbid")

    firstname: str = Field(..., min_length=1)

    lastname: str = Field(..., min_length=1)

    totalprice: int = Field(..., ge=0)

    depositpaid: bool

    bookingdates: BookingDates

    additionalneeds: str | None = None
    
    
#===============================================================================================================================    

    @field_validator("firstname", "lastname")
    @classmethod
    def validate_name(cls, value: str) -> str:

        value = value.strip()

        if not value:
            raise ValueError("name cannot be empty")

        return value




#===============================================================================================================================


class CreateBookingResponse(BaseModel):
    """
    Response model for POST /booking.
    """

    model_config = ConfigDict(extra="forbid")

    bookingid: int = Field(..., gt=0)

    booking: Booking




#===============================================================================================================================

class BookingId(BaseModel):
    """
    Response model for booking ID.
    """

    model_config = ConfigDict(extra="forbid")

    bookingid: int = Field(..., gt=0)


#===============================================================================================================================