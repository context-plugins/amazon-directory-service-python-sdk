from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RejectSharedDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RejectSharedDirectoryError:
    def map(self, status_code: int, content: bytes) -> RejectSharedDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reject_shared_directory_error_mapper: Final[ErrorMapper[RejectSharedDirectoryErrorBody]] = _RejectSharedDirectoryError()
