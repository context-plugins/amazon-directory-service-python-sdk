from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AcceptSharedDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AcceptSharedDirectoryError:
    def map(self, status_code: int, content: bytes) -> AcceptSharedDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


accept_shared_directory_error_mapper: Final[ErrorMapper[AcceptSharedDirectoryErrorBody]] = _AcceptSharedDirectoryError()
