from typing import Optional, Union

import requests

from api.base_api import BaseAPI
from models.booking_model import Booking


class BookingAPI(BaseAPI):
    """
    API client for Restful Booker booking endpoints.
    """

    BOOKING_ENDPOINT = "/booking"



#=========================================================================================================================

    def create_booking(self, booking: Union[Booking, dict]) -> requests.Response:
        """
        Creates a new booking.

        Supports:
            - Booking Pydantic model
            - dict payload
        """

        if isinstance(booking, Booking):
            payload = booking.model_dump(mode="json")
        elif isinstance(booking, dict):
            payload = booking
        else:
            raise TypeError(
                "booking must be either "
                "Booking or dict. "
                f"Received: {type(booking).__name__}"
            )

        headers = {"Content-Type": "application/json", "Accept": "application/json"}

        return self.post(self.BOOKING_ENDPOINT, json=payload, headers=headers)



#=========================================================================================================================

    def get_booking(self, booking_id: int, accept: str = "application/json"  ) -> requests.Response:
        """
        Retrieves a booking by ID.
        """

        headers = {"Accept": accept}

        return self.get(f"{self.BOOKING_ENDPOINT}/{booking_id}", headers=headers)



#=========================================================================================================================

    def get_booking_ids(self, params: Optional[dict] = None) -> requests.Response:
        """
        Retrieves booking IDs.

        Optional filters:
            firstname
            lastname
            checkin
            checkout
        """

        headers = {"Accept": "application/json"}

        return self.get(self.BOOKING_ENDPOINT, params=params, headers=headers)



#=========================================================================================================================

    def update_booking(self, booking_id: int, booking: Union[Booking, dict], token: str  ) -> requests.Response:
        """
        Completely updates an existing booking.
        """

        if isinstance(booking, Booking):
            payload = booking.model_dump(mode="json")
        elif isinstance(booking, dict):
            payload = booking
        else:
            raise TypeError("booking must be either " "Booking or dict.")

        headers = self._authenticated_headers(token)

        return self.put(
            f"{self.BOOKING_ENDPOINT}/{booking_id}", json=payload, headers=headers
        )



#=========================================================================================================================

    def partial_update_booking( self, booking_id: int, payload: dict, token: str  ) -> requests.Response:
        """
        Partially updates an existing booking.
        """

        if not isinstance(payload, dict):
            raise TypeError("payload must be a dictionary.")

        headers = self._authenticated_headers(token)

        return self.patch(
            f"{self.BOOKING_ENDPOINT}/{booking_id}", json=payload, headers=headers
        )



#=========================================================================================================================

    def delete_booking(self, booking_id: int, token: str) -> requests.Response:
        """
        Deletes an existing booking.
        """

        headers = {"Cookie": f"token={token}"}

        return self.delete(f"{self.BOOKING_ENDPOINT}/{booking_id}", headers=headers)




#=========================================================================================================================

    @staticmethod
    def _authenticated_headers(token: str) -> dict:
        """
        Creates headers required for authenticated
        PUT/PATCH operations.
        """

        return {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}",
        }


#=========================================================================================================================