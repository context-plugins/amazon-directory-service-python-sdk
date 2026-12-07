from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterEventTopicErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterEventTopicError:
    def map(self, status_code: int, content: bytes) -> RegisterEventTopicErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_event_topic_error_mapper: Final[ErrorMapper[RegisterEventTopicErrorBody]] = _RegisterEventTopicError()
