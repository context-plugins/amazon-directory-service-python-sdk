from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EnableRadiusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EnableRadiusError:
    def map(self, status_code: int, content: bytes) -> EnableRadiusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


enable_radius_error_mapper: Final[ErrorMapper[EnableRadiusErrorBody]] = _EnableRadiusError()
