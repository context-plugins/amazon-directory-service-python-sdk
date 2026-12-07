from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeHybridAdUpdateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeHybridAdUpdateError:
    def map(self, status_code: int, content: bytes) -> DescribeHybridAdUpdateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_hybrid_ad_update_error_mapper: Final[
    ErrorMapper[DescribeHybridAdUpdateErrorBody]
] = _DescribeHybridAdUpdateError()
