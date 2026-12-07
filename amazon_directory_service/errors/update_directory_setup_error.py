from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDirectorySetupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDirectorySetupError:
    def map(self, status_code: int, content: bytes) -> UpdateDirectorySetupErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_directory_setup_error_mapper: Final[ErrorMapper[UpdateDirectorySetupErrorBody]] = _UpdateDirectorySetupError()
