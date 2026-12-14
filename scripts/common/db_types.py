from datetime import UTC, datetime
from typing import Any, override

from sqlalchemy import DateTime, TypeDecorator
from sqlalchemy.engine import Dialect


class TZDateTime(TypeDecorator[datetime]):
    """A timezone-aware DateTime column that stores and returns values in UTC"""

    impl = DateTime
    cache_ok = True

    @staticmethod
    def _normalize_datetime(value: datetime | None) -> datetime | None:
        if value is None:
            return None
        if value.tzinfo is None:
            return value.replace(tzinfo=UTC)
        return value.astimezone(UTC)

    @override
    def process_bind_param(self, value: datetime | None, dialect: Dialect) -> Any:
        return self._normalize_datetime(value)

    @override
    def process_result_value(self, value: datetime | None, dialect: Dialect) -> Any:
        return self._normalize_datetime(value)
