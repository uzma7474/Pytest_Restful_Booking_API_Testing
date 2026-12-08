from api.base_api_Not_using import BaseAPI
from models.booking_model import Booking, CreateBookingResponse


class BookingAPI(BaseAPI):

    def create_booking(self, booking: Booking) -> CreateBookingResponse:

        response = self.post("/booking", json=booking.model_dump(mode="json"))

        response.raise_for_status()

        return CreateBookingResponse.model_validate(response.json())

    def get_booking(self, booking_id: int) -> Booking:

        response = self.get(f"/booking/{booking_id}")

        response.raise_for_status()

        return Booking.model_validate(response.json())
