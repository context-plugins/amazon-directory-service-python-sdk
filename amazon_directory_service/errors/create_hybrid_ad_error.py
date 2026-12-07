from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateHybridAdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateHybridAdError:
    def map(self, status_code: int, content: bytes) -> CreateHybridAdErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_hybrid_ad_error_mapper: Final[ErrorMapper[CreateHybridAdErrorBody]] = _CreateHybridAdError()
