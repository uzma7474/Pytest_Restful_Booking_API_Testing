from typing import Optional, Union

import requests

from api.base_api_Not_using import BaseAPI
from models.booking_model import Booking


class BookingAPI(BaseAPI):
    """
    API client for Restful Booker booking endpoints.
    """

    BOOKING_ENDPOINT = "/booking"
    
#===============================================================================================================================    

    def create_booking(self, booking: Union[Booking, dict]) -> requests.Response:
        """
        Creates a new booking.
        """

        if isinstance(booking, Booking):
            payload = booking.model_dump(mode="json")
        else:
            payload = booking

        headers = {"Content-Type": "application/json", "Accept": "application/json"}

        return self.post(self.BOOKING_ENDPOINT, json=payload, headers=headers)


#===============================================================================================================================

    def get_booking( self, booking_id: int, accept: str = "application/json"  ) -> requests.Response:
        """
        Retrieves a booking by booking ID.
        """

        headers = {"Accept": accept}

        return self.get(f"{self.BOOKING_ENDPOINT}/{booking_id}", headers=headers)


#===============================================================================================================================

    def get_booking_ids(self, params: Optional[dict] = None) -> requests.Response:
        """
        Retrieves booking IDs.

        Optional filters can be supplied, for example:

            {
                "firstname": "Jim"
            }

            {
                "lastname": "Brown"
            }

            {
                "checkin": "2026-09-10"
            }

            {
                "checkout": "2026-09-15"
            }
        """

        headers = {"Accept": "application/json"}

        return self.get(self.BOOKING_ENDPOINT, params=params, headers=headers)


#===============================================================================================================================

    def update_booking( self, booking_id: int, booking: Union[Booking, dict], token: str ) -> requests.Response:
        """
        Completely updates an existing booking using PUT.
        """

        if isinstance(booking, Booking):
            payload = booking.model_dump(mode="json")
        else:
            payload = booking

        headers = self._authenticated_headers(token)

        return self.put(
            f"{self.BOOKING_ENDPOINT}/{booking_id}", json=payload, headers=headers
        )



#===============================================================================================================================

    def partial_update_booking( self, booking_id: int, payload: dict, token: str ) -> requests.Response:
        """
        Partially updates an existing booking using PATCH.
        """

        headers = self._authenticated_headers(token)

        return self.patch(
            f"{self.BOOKING_ENDPOINT}/{booking_id}", json=payload, headers=headers
        )



#===============================================================================================================================

    def delete_booking(self, booking_id: int, token: str) -> requests.Response:
        """
        Deletes an existing booking.
        """

        headers = {"Cookie": f"token={token}"}

        return self.delete(f"{self.BOOKING_ENDPOINT}/{booking_id}", headers=headers)



#===============================================================================================================================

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


#===============================================================================================================================