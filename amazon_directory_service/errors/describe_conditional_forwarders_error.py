from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeConditionalForwardersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeConditionalForwardersError:
    def map(self, status_code: int, content: bytes) -> DescribeConditionalForwardersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_conditional_forwarders_error_mapper: Final[
    ErrorMapper[DescribeConditionalForwardersErrorBody]
] = _DescribeConditionalForwardersError()
