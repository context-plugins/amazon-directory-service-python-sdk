from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableClientAuthenticationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableClientAuthenticationError:
    def map(self, status_code: int, content: bytes) -> EnableClientAuthenticationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_client_authentication_error_mapper: Final[
    ErrorMapper[EnableClientAuthenticationErrorBody]
] = _EnableClientAuthenticationError()
