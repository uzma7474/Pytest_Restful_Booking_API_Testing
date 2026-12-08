from datetime import date, timedelta

from faker import Faker

from models.booking_dates_model import BookingDates
from models.booking_model import Booking

fake = Faker()


class DataGenerator:
    """
    Generates dynamic test data.
    """


#===============================================================================================================================

    @staticmethod
    def random_firstname() -> str:
        return fake.first_name()


#===============================================================================================================================

    @staticmethod
    def random_lastname() -> str:
        return fake.last_name()


#===============================================================================================================================

    @staticmethod
    def random_price(minimum: int = 1, maximum: int = 1000) -> int:
        return fake.random_int(min=minimum, max=maximum)


#===============================================================================================================================

    @staticmethod
    def random_deposit_paid() -> bool:
        return fake.boolean()


#===============================================================================================================================

    @staticmethod
    def future_dates( checkin_days_from_today: int = 5, stay_length: int = 5   ) -> tuple[str, str]:
        """
        Generate future check-in and check-out dates.
        """

        checkin = date.today() + timedelta(days=checkin_days_from_today)

        checkout = checkin + timedelta(days=stay_length)

        return (checkin.isoformat(), checkout.isoformat())


#===============================================================================================================================

    @classmethod
    def generate_booking(cls, additionalneeds: str = "Breakfast") -> Booking:
        """
        Generate a complete Booking Pydantic object.
        """

        checkin, checkout = cls.future_dates()

        return Booking(
            firstname=cls.random_firstname(),
            lastname=cls.random_lastname(),
            totalprice=cls.random_price(),
            depositpaid=cls.random_deposit_paid(),
            bookingdates=BookingDates(checkin=checkin, checkout=checkout),
            additionalneeds=additionalneeds,
        )


#===============================================================================================================================

    @classmethod
    def generate_booking_dict(cls) -> dict:
        """
        Generate a JSON-compatible booking dictionary.
        """

        booking = cls.generate_booking()

        return booking.model_dump(mode="json")


#===============================================================================================================================

# ------------------------------------------------------------------
# Backward-compatible module-level functions
# ------------------------------------------------------------------


def generate_booking(additionalneeds: str = "Breakfast") -> dict:
    """
    Backward-compatible function.

    Existing tests can use:

        booking = generate_booking()

    Returns a dictionary suitable for requests/json.
    """

    return DataGenerator.generate_booking_dict()



#===============================================================================================================================

def generate_booking_model(additionalneeds: str = "Breakfast") -> Booking:
    """
    Returns the Pydantic Booking model directly.
    """

    return DataGenerator.generate_booking(additionalneeds=additionalneeds)


#===============================================================================================================================
