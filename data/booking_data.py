from copy import deepcopy

from models.booking_model import Booking
from models.booking_dates_model import BookingDates


# ===============================================================================================================================
def valid_booking_not_using():
    """
    Returns a valid booking payload.
    """

    return {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-09-10", "checkout": "2026-09-15"},
        "additionalneeds": "Breakfast",
    }


# ===============================================================================================================================
def valid_booking():

    return Booking(
        firstname="Jim",
        lastname="Brown",
        totalprice=111,
        depositpaid=True,
        bookingdates=BookingDates(checkin="2026-09-10", checkout="2026-09-15"),
        additionalneeds="Breakfast",
    )


# ===============================================================================================================================


def booking_without_additional_needs():
    """
    Valid booking without optional additionalneeds field.
    """

    return {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-09-10", "checkout": "2026-09-15"},
    }


# ===============================================================================================================================


def booking_with_deposit_paid():
    """
    Booking where depositpaid is True.
    """

    payload = valid_booking()
    payload["depositpaid"] = True

    return payload


# ===============================================================================================================================


def booking_without_deposit():
    """
    Booking where depositpaid is False.
    """

    payload = valid_booking()
    payload["depositpaid"] = False

    return payload


# ===============================================================================================================================


def booking_for_update():
    """
    Payload used for complete PUT update.
    """

    return {
        "firstname": "James",
        "lastname": "Wilson",
        "totalprice": 500,
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-10-01", "checkout": "2026-10-10"},
        "additionalneeds": "Lunch",
    }


# ===============================================================================================================================


def booking_for_partial_update():
    """
    Payload used for PATCH request.
    """

    return {"firstname": "UpdatedName"}


# ===============================================================================================================================


def booking_with_custom_name(firstname, lastname):
    """
    Creates a booking with custom customer names.
    """

    payload = valid_booking()

    payload["firstname"] = firstname
    payload["lastname"] = lastname

    return payload


# ===============================================================================================================================


def booking_with_custom_price(price):
    """
    Creates a booking with a custom total price.
    """

    payload = valid_booking()
    payload["totalprice"] = price

    return payload


# ===============================================================================================================================


def booking_with_custom_dates(checkin, checkout):
    """
    Creates a booking with custom dates.
    """

    payload = valid_booking()

    payload["bookingdates"] = {"checkin": checkin, "checkout": checkout}

    return payload


# ===============================================================================================================================


def clone_booking():
    """
    Returns an independent copy of the valid booking.
    Useful when modifying a payload inside a test.
    """

    return deepcopy(valid_booking())


# ===============================================================================================================================
