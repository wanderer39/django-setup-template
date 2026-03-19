import logging

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context) -> Response:
    request = context.get("request")
    response: Response | None = exception_handler(exc, context)

    # Known exceptions
    if response is not None:
        response.data = {'error': str(exc), 'status_code': response.status_code}
        return response

    # Unknown exceptions
    logger.error(f"Unhandled error at {request.method} {request.path}", exc_info=exc)

    return Response({'error': 'Something went wrong.', 'status_code': 500}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
