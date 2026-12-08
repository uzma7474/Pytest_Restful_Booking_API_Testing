from typing import Union

import requests

from api.base_api_Not_using import BaseAPI
from models.auth_model import AuthRequest


class AuthAPI(BaseAPI):
    """
    API client for authentication endpoints.
    """

    AUTH_ENDPOINT = "/auth"
    
    
#===============================================================================================================================    

    def create_token( self,  auth_request: Union[AuthRequest, dict] ) -> requests.Response:
        """
        Creates an authentication token.

        Supports either:
            AuthRequest Pydantic model
        or:
            dictionary payload
        """

        if isinstance(auth_request, AuthRequest):
            payload = auth_request.model_dump()
        else:
            payload = auth_request

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

        return self.post( self.AUTH_ENDPOINT, json=payload, headers=headers  )
    
    
    #===============================================================================================================================