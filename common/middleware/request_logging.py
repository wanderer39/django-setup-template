import logging
from collections.abc import Callable
from time import perf_counter
from typing import TypeAlias

from django.http import HttpRequest, HttpResponse

request_logger = logging.getLogger("request.incoming")
response_logger = logging.getLogger("request.outgoing")

ResponseHandler: TypeAlias = Callable[[HttpRequest], HttpResponse]


class RequestLoggingMiddleware:
    """Log incoming requests and outgoing responses."""

    def __init__(self, get_response: ResponseHandler) -> None:
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        start_time: float = perf_counter()

        request_data: dict[str, object] = {
            "method": request.method,
            "ip_address": request.META.get("REMOTE_ADDR", "-"),
            "path": request.path,
        }

        # Log incoming request
        request_logger.info("Incoming request", extra=request_data)

        try:
            response = self.get_response(request)
        except Exception:
            duration = perf_counter() - start_time
            response_logger.exception(
                "Request failed",
                extra={
                    **request_data,
                    "status_code": 500,
                    "duration": self._format_duration(duration),
                }
            )
            raise

        duration = perf_counter() - start_time

        # Log outgoing response
        response_logger.info(
            "Outgoing response",
            extra={
                **request_data,
                "status_code": response.status_code,
                "duration": self._format_duration(duration),
            },
        )

        return response

    @staticmethod
    def _format_duration(duration: float) -> str:
        """Convert duration into a readable format."""

        if duration < 1:
            return f"{duration * 1000:.2f} ms"

        return f"{duration:.2f} s"