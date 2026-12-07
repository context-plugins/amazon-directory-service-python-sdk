from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResetUserPasswordErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResetUserPasswordError:
    def map(self, status_code: int, content: bytes) -> ResetUserPasswordErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reset_user_password_error_mapper: Final[ErrorMapper[ResetUserPasswordErrorBody]] = _ResetUserPasswordError()
