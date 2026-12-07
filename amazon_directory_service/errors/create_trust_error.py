from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateTrustErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateTrustError:
    def map(self, status_code: int, content: bytes) -> CreateTrustErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_trust_error_mapper: Final[ErrorMapper[CreateTrustErrorBody]] = _CreateTrustError()
