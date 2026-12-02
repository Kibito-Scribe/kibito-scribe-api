from dataclasses import dataclass, field, replace
from datetime import UTC, datetime
from typing import Self
from uuid import UUID, uuid4


def _now() -> datetime:
    return datetime.now(UTC)


@dataclass(frozen=True, slots=True, kw_only=True)
class DefaultEntity:
    """Base for domain entities.

    Attributes:
        id: entity identifier.
        created_at: creation time, in UTC.
        updated_at: last update time, in UTC.
        deleted_at: soft deletion time, or None if active.

    Methods:
        is_deleted: tells whether the entity was soft deleted.
        touch: returns a copy with updated_at refreshed.
        soft_delete: returns a copy marked as deleted.
    """

    id: UUID = field(default_factory=uuid4)
    created_at: datetime = field(default_factory=_now)
    updated_at: datetime = field(default_factory=_now)
    deleted_at: datetime | None = None

    @property
    def is_deleted(self) -> bool:
        """Tells whether the entity was soft deleted."""
        return self.deleted_at is not None

    def touch(self) -> Self:
        """Returns a copy with updated_at refreshed."""
        return replace(self, updated_at=_now())

    def soft_delete(self) -> Self:
        """Returns a copy marked as deleted."""
        now = _now()
        return replace(self, deleted_at=now, updated_at=now)
