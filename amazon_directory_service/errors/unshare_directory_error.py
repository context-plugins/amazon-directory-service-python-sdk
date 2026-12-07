from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UnshareDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UnshareDirectoryError:
    def map(self, status_code: int, content: bytes) -> UnshareDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


unshare_directory_error_mapper: Final[ErrorMapper[UnshareDirectoryErrorBody]] = _UnshareDirectoryError()
