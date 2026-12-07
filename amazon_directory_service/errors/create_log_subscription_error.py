from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateLogSubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateLogSubscriptionError:
    def map(self, status_code: int, content: bytes) -> CreateLogSubscriptionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_log_subscription_error_mapper: Final[ErrorMapper[CreateLogSubscriptionErrorBody]] = _CreateLogSubscriptionError()
