from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteTrustErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteTrustError:
    def map(self, status_code: int, content: bytes) -> DeleteTrustErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_trust_error_mapper: Final[ErrorMapper[DeleteTrustErrorBody]] = _DeleteTrustError()
