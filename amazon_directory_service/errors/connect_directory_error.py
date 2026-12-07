from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ConnectDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ConnectDirectoryError:
    def map(self, status_code: int, content: bytes) -> ConnectDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


connect_directory_error_mapper: Final[ErrorMapper[ConnectDirectoryErrorBody]] = _ConnectDirectoryError()
