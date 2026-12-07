from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnshareDirectory2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnshareDirectory2Error:
    def map(self, status_code: int, content: bytes) -> UnshareDirectory2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unshare_directory2_error_mapper: Final[ErrorMapper[UnshareDirectory2ErrorBody]] = _UnshareDirectory2Error()
