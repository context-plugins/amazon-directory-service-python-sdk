from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableClientAuthenticationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableClientAuthenticationError:
    def map(self, status_code: int, content: bytes) -> DisableClientAuthenticationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_client_authentication_error_mapper: Final[
    ErrorMapper[DisableClientAuthenticationErrorBody]
] = _DisableClientAuthenticationError()
