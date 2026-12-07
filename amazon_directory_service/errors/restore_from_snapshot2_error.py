from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RestoreFromSnapshot2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RestoreFromSnapshot2Error:
    def map(self, status_code: int, content: bytes) -> RestoreFromSnapshot2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


restore_from_snapshot2_error_mapper: Final[ErrorMapper[RestoreFromSnapshot2ErrorBody]] = _RestoreFromSnapshot2Error()
