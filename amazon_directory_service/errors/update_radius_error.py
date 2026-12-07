from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRadiusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRadiusError:
    def map(self, status_code: int, content: bytes) -> UpdateRadiusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_radius_error_mapper: Final[ErrorMapper[UpdateRadiusErrorBody]] = _UpdateRadiusError()
