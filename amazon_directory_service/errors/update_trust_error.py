from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateTrustErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateTrustError:
    def map(self, status_code: int, content: bytes) -> UpdateTrustErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_trust_error_mapper: Final[ErrorMapper[UpdateTrustErrorBody]] = _UpdateTrustError()
