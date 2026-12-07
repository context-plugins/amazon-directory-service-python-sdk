from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableSsoErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableSsoError:
    def map(self, status_code: int, content: bytes) -> EnableSsoErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_sso_error_mapper: Final[ErrorMapper[EnableSsoErrorBody]] = _EnableSsoError()
