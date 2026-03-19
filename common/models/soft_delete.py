from typing import override, Self

from django.db import models
from django.db.models.query import QuerySet


class SoftDeleteManager(models.Manager["SoftDeleteModel"]):
    """Manager that excludes soft-deleted objects."""

    @override
    def get_queryset(self) -> QuerySet[SoftDeleteModel]:
        """Getting queryset function for Soft Delete models."""
        return super().get_queryset().filter(is_deleted=False)


class SoftDeleteModel(models.Model):
    """Abstract model to model tables having soft-deletable objects"""
    is_deleted: models.BooleanField = models.BooleanField(default=False)

    objects: SoftDeleteManager = SoftDeleteManager()
    all_objects: models.Manager[Self]

    def delete(self, using: str | None = None, keep_parents: bool = False) -> tuple[int, dict[str, int]]:
        """Delete function for soft deleting a model object instance."""
        self.is_deleted = True
        self.save(using=using, update_fields=["is_deleted"])
        return 1, {self._meta.label: 1}

    def undelete(self) -> None:
        """Undelete function for recovering a model object instance."""
        self.is_deleted = False
        self.save(update_fields=["is_deleted"])

    def permanent_delete(self, using: str | None = None, keep_parents: bool = False) -> tuple[int, dict[str, int]]:
        """Delete function for permanently deleting a model object instance."""
        return super().delete(using=using, keep_parents=keep_parents)

    class Meta:
        """Metaclass for Soft Delete Model"""
        abstract = True
