from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ShareDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ShareDirectoryError:
    def map(self, status_code: int, content: bytes) -> ShareDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


share_directory_error_mapper: Final[ErrorMapper[ShareDirectoryErrorBody]] = _ShareDirectoryError()
