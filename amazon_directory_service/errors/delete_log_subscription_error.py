from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteLogSubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteLogSubscriptionError:
    def map(self, status_code: int, content: bytes) -> DeleteLogSubscriptionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_log_subscription_error_mapper: Final[ErrorMapper[DeleteLogSubscriptionErrorBody]] = _DeleteLogSubscriptionError()
