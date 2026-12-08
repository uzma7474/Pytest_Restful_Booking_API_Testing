import logging
from typing import Any, Optional

import requests

from utils.api_logger import APILogger

logger = logging.getLogger(__name__)


class BaseAPI:
    """
    Base API client containing common HTTP methods.
    """
    
#========================================================================================================================    

    def __init__(self, base_url: str, timeout: int = 30) -> None:

        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        self.session = requests.Session()

        self.session.headers.update({"Accept": "application/json"})


#========================================================================================================================

    def _build_url(self, endpoint: str) -> str:

        if not endpoint.startswith("/"):
            endpoint = f"/{endpoint}"

        return f"{self.base_url}{endpoint}"


#========================================================================================================================

    def _request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:

        url = self._build_url(endpoint)

        kwargs.setdefault("timeout", self.timeout)

        headers = kwargs.get("headers") or {}

        body = kwargs.get("json")

        APILogger.log_request(method=method, url=url, headers=headers, body=body)

        response = self.session.request(method=method.upper(), url=url, **kwargs)

        APILogger.log_response(response)

        return response


#========================================================================================================================

    def get(self, endpoint: str, params: Optional[dict] = None, headers: Optional[dict] = None, **kwargs: Any,) -> requests.Response:

        return self._request("GET", endpoint, params=params, headers=headers, **kwargs)


#========================================================================================================================

    def post( self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None, **kwargs: Any, ) -> requests.Response:

        return self._request( "POST", endpoint, json=json, data=data, headers=headers, **kwargs    )



#========================================================================================================================

    def put(self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None, **kwargs: Any, ) -> requests.Response:

        return self._request( "PUT", endpoint, json=json, data=data, headers=headers, **kwargs  )



#========================================================================================================================

    def patch( self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None, **kwargs: Any,
    ) -> requests.Response:

        return self._request( "PATCH", endpoint, json=json, data=data, headers=headers, **kwargs)



#========================================================================================================================

    def delete( self, endpoint: str, headers: Optional[dict] = None, **kwargs: Any ) -> requests.Response:

        return self._request("DELETE", endpoint, headers=headers, **kwargs)


#========================================================================================================================