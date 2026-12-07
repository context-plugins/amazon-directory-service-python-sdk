from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateConditionalForwarderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateConditionalForwarderError:
    def map(self, status_code: int, content: bytes) -> CreateConditionalForwarderErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_conditional_forwarder_error_mapper: Final[
    ErrorMapper[CreateConditionalForwarderErrorBody]
] = _CreateConditionalForwarderError()
