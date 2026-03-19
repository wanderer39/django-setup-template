from typing import TypeVar, override

from django.contrib import admin
from django.db import models
from django.db.models.query import QuerySet
from django.http.request import HttpRequest

ModelType = TypeVar("ModelType", bound=models.Model)


class SoftDeleteModelAdmin(admin.ModelAdmin[ModelType]):
    """Soft Delete Model Admin"""

    @override
    def delete_queryset(self, request: HttpRequest, queryset: QuerySet[ModelType]) -> None:
        queryset.update(is_deleted=True)

    @override
    def get_queryset(self, request: HttpRequest) -> QuerySet[ModelType]:
        return super().get_queryset(request).filter(is_deleted=False)
