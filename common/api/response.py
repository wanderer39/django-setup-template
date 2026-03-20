"""Standardized API response envelope.

Success:
    {"success": true, "message": "...", "data": ...}

Error:
    {"success": false, "error": {"code": "...", "message": "...", "details": ...}}

Errors are produced by common.api.exceptions.custom_exception_handler.
"""

from rest_framework import status
from rest_framework.response import Response


def success_response(
    data: object = None,
    *,
    message: str = "",
    status_code: int = status.HTTP_200_OK,
    headers: dict[str, str] | None = None,
) -> Response:
    """Return a standardized successful response."""
    return Response({"success": True, "message": message, "data": data}, status=status_code, headers=headers)


def created_response(data: object = None, *, message: str = "Created.") -> Response:
    """Return a standardized HTTP 201 response."""
    return success_response(data, message=message, status_code=status.HTTP_201_CREATED)


def no_content_response() -> Response:
    """Return an empty HTTP 204 response."""
    return Response(status=status.HTTP_204_NO_CONTENT)


def error_response(
    *,
    code: str,
    message: str,
    details: object = None,
    status_code: int = status.HTTP_400_BAD_REQUEST,
) -> Response:
    """Return a standardized error response."""
    return Response({"success": False, "error": {"code": code, "message": message, "details": details}}, status=status_code)
