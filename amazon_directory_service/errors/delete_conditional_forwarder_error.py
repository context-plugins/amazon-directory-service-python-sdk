from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteConditionalForwarderErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteConditionalForwarderError:
    def map(self, status_code: int, content: bytes) -> DeleteConditionalForwarderErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_conditional_forwarder_error_mapper: Final[
    ErrorMapper[DeleteConditionalForwarderErrorBody]
] = _DeleteConditionalForwarderError()
