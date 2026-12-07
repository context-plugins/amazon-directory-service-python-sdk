from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableLdapsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableLdapsError:
    def map(self, status_code: int, content: bytes) -> DisableLdapsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_ldaps_error_mapper: Final[ErrorMapper[DisableLdapsErrorBody]] = _DisableLdapsError()
