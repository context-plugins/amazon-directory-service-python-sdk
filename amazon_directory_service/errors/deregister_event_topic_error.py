from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeregisterEventTopicErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeregisterEventTopicError:
    def map(self, status_code: int, content: bytes) -> DeregisterEventTopicErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deregister_event_topic_error_mapper: Final[ErrorMapper[DeregisterEventTopicErrorBody]] = _DeregisterEventTopicError()
