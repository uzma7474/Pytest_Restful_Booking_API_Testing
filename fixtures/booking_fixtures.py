import pytest

from assertions.booking_assertions import BookingAssertions
from utils.data_generator import DataGenerator

# ========================================================================================================================

# This is where we make the booking tests independent.

# A very important pattern is:

# Create booking
#       ↓
# capture booking ID
#       ↓
# test uses booking ID
#       ↓
# cleanup booking

# That is much better than using:

# booking_id = 1

# throughout the suite.


# =========================================================================================================================


@pytest.fixture
def booking_payload() -> dict:
    """
    Generates dynamic booking test data.

    Returns:
        dict: JSON-compatible booking payload.
    """

    return DataGenerator.generate_booking_dict()


# ========================================================================================================================


@pytest.fixture
def create_booking(booking_api, booking_payload) -> dict:
    """
    Creates a booking and returns useful booking information.

    The booking is intentionally NOT deleted here because
    the calling test may need to perform additional operations.
    """

    response = booking_api.create_booking(booking_payload)

    BookingAssertions.assert_create_booking_response(response)

    booking_id = BookingAssertions.assert_booking_id(response)

    return {"booking_id": booking_id, "payload": booking_payload, "response": response}


# ========================================================================================================================


@pytest.fixture
def booking_id(create_booking) -> int:
    """
    Returns a dynamically created booking ID.
    """

    return create_booking["booking_id"]


# ========================================================================================================================


@pytest.fixture
def existing_booking(booking_api, create_booking) -> dict:
    """
    Retrieves the dynamically created booking.

    Returns both the booking ID and GET response.
    """

    booking_id = create_booking["booking_id"]

    response = booking_api.get_booking(booking_id)

    BookingAssertions.assert_booking_exists(response)

    return {
        "booking_id": booking_id,
        "response": response,
        "payload": create_booking["payload"],
    }


# ========================================================================================================================


@pytest.fixture
def updated_booking_payload() -> dict:
    """
    Generates a complete booking payload for PUT.
    """

    return DataGenerator.generate_booking_dict()


# ========================================================================================================================


@pytest.fixture
def partial_update_payload() -> dict:
    """
    Returns payload for PATCH.
    """

    return {"firstname": "PartialUpdate"}


# ========================================================================================================================


@pytest.fixture
def cleanup_booking(booking_api, auth_token, booking_id):
    """
    Deletes the dynamically created booking after the test.

    This fixture is intentionally used as a test dependency.
    The teardown runs after the test completes.
    """

    yield booking_id

    response = booking_api.delete_booking(booking_id, auth_token)

    # A booking may already have been deleted by a test.
    # 201 = successfully deleted.
    # 404 = already gone.
    assert response.status_code in [201, 404], (
        f"Booking cleanup failed.\n"
        f"Booking ID: {booking_id}\n"
        f"Status: {response.status_code}\n"
        f"Response: {response.text}"
    )


# ========================================================================================================================


@pytest.fixture
def booking_for_cleanup(booking_api, auth_token):
    """
    Creates a booking and automatically removes it
    after the test if it still exists.
    """

    payload = DataGenerator.generate_booking_dict()

    create_response = booking_api.create_booking(payload)

    BookingAssertions.assert_create_booking_response(create_response)

    booking_id = BookingAssertions.assert_booking_id(create_response)

    yield {"booking_id": booking_id, "payload": payload}

    # ---------------------------------------------------------
    # CLEANUP
    # ---------------------------------------------------------

    get_response = booking_api.get_booking(booking_id)

    # Already deleted by the test
    if get_response.status_code == 404:
        return

    # Booking still exists -> delete it
    if get_response.status_code == 200:

        delete_response = booking_api.delete_booking(booking_id, auth_token)

        assert delete_response.status_code in (201, 404), (
            f"Failed to clean booking {booking_id}. "
            f"Status: {delete_response.status_code}\n"
            f"Response: {delete_response.text}"
        )


# ========================================================================================================================
# Not Working
# @pytest.fixture
# def booking_for_cleanup(booking_api, auth_token):
#     """
#     Creates a booking specifically for tests that need
#     to control deletion/cleanup.
#     """

#     payload = DataGenerator.generate_booking_dict()

#     create_response = booking_api.create_booking(payload)

#     BookingAssertions.assert_create_booking_response(create_response)

#     booking_id = BookingAssertions.assert_booking_id(create_response)

#     yield {"booking_id": booking_id, "payload": payload}

#     delete_response = booking_api.delete_booking(booking_id, auth_token)

#     assert delete_response.status_code in [201, 404], (
#         f"Failed to clean booking {booking_id}. "
#         f"Status={delete_response.status_code}"
#     )


# ========================================================================================================================
