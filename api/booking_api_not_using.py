from api.base_api_Not_using import BaseAPI


class BookingAPI(BaseAPI):

    def create_booking(self, payload):

        return self.post("/booking", json=payload)
    
#===============================================================================================================================    

    def get_booking(self, booking_id):

        return self.get(f"/booking/{booking_id}")

#===============================================================================================================================

    def get_booking_ids(self, params=None):

        return self.get("/booking", params=params)

#===============================================================================================================================

    def update_booking(self, booking_id, payload, token):

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}",
        }

        return self.put(f"/booking/{booking_id}", json=payload, headers=headers)


#===============================================================================================================================

    def partial_update_booking(self, booking_id, payload, token):

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "Cookie": f"token={token}",
        }

        return self.patch(f"/booking/{booking_id}", json=payload, headers=headers)



#===============================================================================================================================

    def delete_booking(self, booking_id, token):

        headers = {"Cookie": f"token={token}"}

        return self.delete(f"/booking/{booking_id}", headers=headers)


#===============================================================================================================================