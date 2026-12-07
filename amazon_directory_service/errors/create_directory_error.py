from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDirectoryError:
    def map(self, status_code: int, content: bytes) -> CreateDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_directory_error_mapper: Final[ErrorMapper[CreateDirectoryErrorBody]] = _CreateDirectoryError()
