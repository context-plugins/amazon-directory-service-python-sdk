from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDirectoryError:
    def map(self, status_code: int, content: bytes) -> DeleteDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_directory_error_mapper: Final[ErrorMapper[DeleteDirectoryErrorBody]] = _DeleteDirectoryError()
