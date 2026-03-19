from typing import override

from rest_framework.pagination import (
    CursorPagination,
    LimitOffsetPagination,
    PageNumberPagination,
)
from rest_framework.response import Response


class CustomPageNumberPagination(PageNumberPagination):
    """User-friendly pagination for small datasets."""

    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100

    @override
    def get_paginated_response(self, data: object) -> Response:
        page = self.page
        request = self.request

        if page is None:
            raise RuntimeError("Pagination has not been initialized.")

        if request is None:
            raise RuntimeError("Pagination request has not been initialized.")

        return Response({
            "metadata": {
                "total_items": page.paginator.count,
                "total_pages": page.paginator.num_pages,
                "current_page": page.number,
                "page_size": self.get_page_size(request),
            },
            "navigation": {
                "has_next": page.has_next(),
                "next_link": self.get_next_link(),
                "has_previous": page.has_previous(),
                "previous_link": self.get_previous_link(),
            },
            "data": data,
        })


class CustomLimitOffsetPagination(LimitOffsetPagination):
    """Static datasets where performance is not major concern."""

    default_limit = 20
    max_limit = 100

    @override
    def get_paginated_response(self, data: object) -> Response:
        limit = self.limit
        offset = self.offset
        count = self.count

        if limit is None or offset is None or count is None:
            raise RuntimeError("Pagination has not been initialized.")

        return Response({
            "total_count": count,
            "limit": limit,
            "offset": offset,
            "next_offset": self.get_next_offset(),
            "previous_offset": self.get_previous_offset(),
            "next_link": self.get_next_link(),
            "previous_link": self.get_previous_link(),
            "items": data,
        })

    def get_next_offset(self) -> int | None:
        limit = self.limit
        offset = self.offset
        count = self.count

        if limit is None or offset is None or count is None:
            return None

        if offset + limit >= count:
            return None

        return offset + limit

    def get_previous_offset(self) -> int | None:
        limit = self.limit
        offset = self.offset

        if limit is None or offset is None:
            return None

        if offset <= 0:
            return None

        return max(0, offset - limit)


class CustomCursorPagination(CursorPagination):
    """Large, real-time datasets with frequent updates."""

    page_size = 25
    ordering = "-created_at"

    @override
    def get_paginated_response(self, data: object) -> Response:
        return Response({
            "next_cursor": self.get_next_link(),
            "previous_cursor": self.get_previous_link(),
            "results": data,
            "page_size": self.page_size,
        })
