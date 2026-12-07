from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableLdapsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableLdapsError:
    def map(self, status_code: int, content: bytes) -> EnableLdapsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_ldaps_error_mapper: Final[ErrorMapper[EnableLdapsErrorBody]] = _EnableLdapsError()
