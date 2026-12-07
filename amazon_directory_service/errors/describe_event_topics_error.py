from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventTopicsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventTopicsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventTopicsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_topics_error_mapper: Final[ErrorMapper[DescribeEventTopicsErrorBody]] = _DescribeEventTopicsError()
