import logging
from collections.abc import Callable
from time import perf_counter
from typing import TypeAlias

from django.http import HttpRequest, HttpResponse

logger = logging.getLogger("request")

ResponseHandler: TypeAlias = Callable[[HttpRequest], HttpResponse]


class RequestLoggingMiddleware:
    """Log incoming requests and outgoing responses."""

    def __init__(self, get_response: ResponseHandler) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        start_time: float | int = perf_counter()

        request_data: dict[str, object] = {
            "method": request.method,
            "ip_address": request.META.get("REMOTE_ADDR"),
            "path": request.path,
        }

        logger.info("Incoming request", extra=request_data)

        response: HttpResponse = self.get_response(request)

        duration: float | int = perf_counter() - start_time

        response_data: dict[str, object] = {
            "status_code": response.status_code,
            "duration": duration,
        }

        logger.info("Outgoing response", extra=response_data)

        return response
