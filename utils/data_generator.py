from datetime import date, timedelta

from faker import Faker

from models.booking_dates_model import BookingDates
from models.booking_model import Booking

fake = Faker()


class DataGenerator:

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
    def future_dates(checkin_days_from_today: int = 5, stay_length: int = 5  ) -> tuple[str, str]:

        checkin = date.today() + timedelta(days=checkin_days_from_today)

        checkout = checkin + timedelta(days=stay_length)

        return (checkin.isoformat(), checkout.isoformat())



#===============================================================================================================================

    @classmethod
    def generate_booking(cls, additionalneeds: str = "Breakfast") -> Booking:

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

        return cls.generate_booking().model_dump(mode="json")



#===============================================================================================================================

def generate_booking(additionalneeds: str = "Breakfast") -> dict:
    """
    Backward-compatible function.
    """

    return DataGenerator.generate_booking_dict()

#===============================================================================================================================