"""Standardized response envelope.

Success: {"success": true, "message": "...", "data": ...}
Error:   {"success": false, "error": {"code", "message", "details"}}
(errors are produced by common.api.exceptions.custom_exception_handler)
"""
from typing import Any

from rest_framework import status
from rest_framework.response import Response


def success_response(
    data: Any = None,
    *,
    message: str = "",
    status_code: int = status.HTTP_200_OK,
    headers: dict[str, str] | None = None,
) -> Response:
    return Response(
        {"success": True, "message": message, "data": data},
        status=status_code,
        headers=headers,
    )


def created_response(data: Any = None, *, message: str = "Created.") -> Response:
    return success_response(data, message=message, status_code=status.HTTP_201_CREATED)


def no_content_response() -> Response:
    return Response(status=status.HTTP_204_NO_CONTENT)


def error_response(
    *,
    code: str,
    message: str,
    details: Any = None,
    status_code: int = status.HTTP_400_BAD_REQUEST,
) -> Response:
    return Response(
        {"success": False, "error": {"code": code, "message": message, "details": details}},
        status=status_code,
    )
