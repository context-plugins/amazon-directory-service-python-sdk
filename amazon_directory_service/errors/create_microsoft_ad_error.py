from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateMicrosoftAdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateMicrosoftAdError:
    def map(self, status_code: int, content: bytes) -> CreateMicrosoftAdErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_microsoft_ad_error_mapper: Final[ErrorMapper[CreateMicrosoftAdErrorBody]] = _CreateMicrosoftAdError()
