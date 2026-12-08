from datetime import date

from pydantic import BaseModel, ConfigDict, field_validator


#===============================================================================================================================

class BookingDates(BaseModel):
    """
    Model representing booking check-in and check-out dates.
    This model represents:

    {
    "checkin": "2026-09-10",
    "checkout": "2026-09-15"
    }
    """

    model_config = ConfigDict(extra="forbid")

    checkin: date
    checkout: date

    @field_validator("checkout")
    @classmethod
    def validate_checkout(cls, checkout: date, info) -> date:
        """
        Ensures checkout date is not before check-in date.
        """

        checkin = info.data.get("checkin")

        if checkin and checkout < checkin:
            raise ValueError("checkout date cannot be before checkin date")

        return checkout


#===============================================================================================================================