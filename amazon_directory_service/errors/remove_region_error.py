from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveRegionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveRegionError:
    def map(self, status_code: int, content: bytes) -> RemoveRegionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_region_error_mapper: Final[ErrorMapper[RemoveRegionErrorBody]] = _RemoveRegionError()
