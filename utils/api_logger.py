import json
from typing import Any

import requests

from utils.logger import Logger

logger = Logger.get_logger("api_logger")


class APILogger:
    """
    Logs API request and response information.
    """

    SENSITIVE_HEADERS = {"authorization", "cookie", "set-cookie"}

    SENSITIVE_FIELDS = {"password", "token", "authorization"}


#===============================================================================================================================

    @classmethod
    def _mask_headers(cls, headers: dict[str, Any]) -> dict[str, Any]:
        """
        Masks sensitive headers before logging.
        """

        masked = {}

        for key, value in headers.items():

            if key.lower() in cls.SENSITIVE_HEADERS:
                masked[key] = "***MASKED***"
            else:
                masked[key] = value

        return masked


#===============================================================================================================================

    @classmethod
    def _mask_payload(cls, payload: Any) -> Any:
        """
        Masks sensitive values in JSON payloads.
        """

        if isinstance(payload, dict):

            result = {}

            for key, value in payload.items():

                if key.lower() in cls.SENSITIVE_FIELDS:
                    result[key] = "***MASKED***"

                else:
                    result[key] = cls._mask_payload(value)

            return result

        if isinstance(payload, list):

            return [cls._mask_payload(item) for item in payload]

        return payload


#===============================================================================================================================

    @classmethod
    def log_request(
        cls, method: str, url: str, headers: dict | None = None, body: Any = None
    ) -> None:
        """
        Logs API request details.
        """

        logger.info("========== API REQUEST ==========")

        logger.info("Method : %s", method.upper())

        logger.info("URL    : %s", url)

        if headers:

            logger.info("Headers: %s", cls._mask_headers(headers))

        if body is not None:

            masked_body = cls._mask_payload(body)

            logger.info("Body   : %s", cls._format_body(masked_body))


#===============================================================================================================================

    @classmethod
    def log_response(cls, response: requests.Response) -> None:
        """
        Logs API response details.
        """

        logger.info("========== API RESPONSE ==========")

        logger.info("Status       : %s", response.status_code)

        logger.info("Response Time: %.3f sec", response.elapsed.total_seconds())

        logger.info("URL          : %s", response.url)

        logger.info("Headers      : %s", cls._mask_headers(dict(response.headers)))

        try:

            body = response.json()

            body = cls._mask_payload(body)

            logger.info("Body         : %s", cls._format_body(body))

        except ValueError:

            logger.info("Body         : %s", response.text)

        logger.info("==================================")


#===============================================================================================================================

    @staticmethod
    def _format_body(body: Any) -> str:
        """
        Formats JSON for readable logging.
        """

        try:

            return json.dumps(body, indent=2)

        except TypeError:

            return str(body)


#===============================================================================================================================