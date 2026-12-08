import logging
from typing import Any, Optional

import requests

logger = logging.getLogger(__name__)


class BaseAPI:
    """
    Base API client containing common HTTP methods.

    All endpoint-specific API classes inherit from this class.
    """

    def __init__(self, base_url: str, timeout: int = 30) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

        self.session.headers.update({"Accept": "application/json"})
        
#===============================================================================================================================        

    def _build_url(self, endpoint: str) -> str:
        """
        Builds the complete API URL.
        """

        if not endpoint.startswith("/"):
            endpoint = f"/{endpoint}"

        return f"{self.base_url}{endpoint}"


#===============================================================================================================================

    def _request(self, method: str, endpoint: str, **kwargs: Any) -> requests.Response:
        """
        Executes an HTTP request and logs basic request/response details.
        """

        url = self._build_url(endpoint)

        kwargs.setdefault("timeout", self.timeout)

        logger.info("API Request | Method=%s | URL=%s", method.upper(), url)

        response = self.session.request(method=method.upper(), url=url, **kwargs)

        logger.info("API Response | Status=%s | URL=%s", response.status_code, url)

        return response


#===============================================================================================================================

    def get(self, endpoint: str, params: Optional[dict] = None, headers: Optional[dict] = None, **kwargs: Any,) -> requests.Response:
        """
        Sends GET request.
        """

        return self._request("GET", endpoint, params=params, headers=headers, **kwargs)


#===============================================================================================================================

    def post(self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None,  **kwargs: Any,) -> requests.Response:
        """
        Sends POST request.
        """

        return self._request(
            "POST", endpoint, json=json, data=data, headers=headers, **kwargs
        )


#===============================================================================================================================

    def put(self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None, **kwargs: Any,) -> requests.Response:
        """
        Sends PUT request.
        """

        return self._request(
            "PUT", endpoint, json=json, data=data, headers=headers, **kwargs
        )



#===============================================================================================================================

    def patch(self, endpoint: str, json: Optional[dict] = None, data: Any = None, headers: Optional[dict] = None, **kwargs: Any,) -> requests.Response:
        """
        Sends PATCH request.
        """

        return self._request(
            "PATCH", endpoint, json=json, data=data, headers=headers, **kwargs
        )




#===============================================================================================================================

    def delete(self, endpoint: str, headers: Optional[dict] = None, **kwargs: Any,) -> requests.Response:
        """
        Sends DELETE request.
        """

        return self._request("DELETE", endpoint, headers=headers, **kwargs)


#===============================================================================================================================
