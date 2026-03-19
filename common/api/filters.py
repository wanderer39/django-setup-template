"""Reusable django-filter pieces.

    class ArticleFilter(TimeStampedFilterSet):
        status = CharInFilter(field_name="status")       # ?status=draft,live

        class Meta:
            model = Article
            fields = ["author"]
"""
import django_filters as filters


class CharInFilter(filters.BaseInFilter, filters.CharFilter):
    """Comma-separated values: ?field=a,b,c"""


class NumberInFilter(filters.BaseInFilter, filters.NumberFilter):
    """Comma-separated numbers: ?id=1,2,3"""


class UUIDInFilter(filters.BaseInFilter, filters.UUIDFilter):
    """Comma-separated UUIDs."""


class TimeStampedFilterSet(filters.FilterSet):
    """Range filters for models using TimeStampedModel."""

    created_after = filters.IsoDateTimeFilter(field_name="created_at", lookup_expr="gte")
    created_before = filters.IsoDateTimeFilter(field_name="created_at", lookup_expr="lte")
    updated_after = filters.IsoDateTimeFilter(field_name="updated_at", lookup_expr="gte")
    updated_before = filters.IsoDateTimeFilter(field_name="updated_at", lookup_expr="lte")