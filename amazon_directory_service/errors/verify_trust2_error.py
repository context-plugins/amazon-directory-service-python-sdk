from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyTrust2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyTrust2Error:
    def map(self, status_code: int, content: bytes) -> VerifyTrust2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_trust2_error_mapper: Final[ErrorMapper[VerifyTrust2ErrorBody]] = _VerifyTrust2Error()
