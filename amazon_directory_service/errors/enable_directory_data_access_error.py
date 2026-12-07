from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableDirectoryDataAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableDirectoryDataAccessError:
    def map(self, status_code: int, content: bytes) -> EnableDirectoryDataAccessErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_directory_data_access_error_mapper: Final[
    ErrorMapper[EnableDirectoryDataAccessErrorBody]
] = _EnableDirectoryDataAccessError()
