from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListLogSubscriptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListLogSubscriptionsError:
    def map(self, status_code: int, content: bytes) -> ListLogSubscriptionsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_log_subscriptions_error_mapper: Final[ErrorMapper[ListLogSubscriptionsErrorBody]] = _ListLogSubscriptionsError()
