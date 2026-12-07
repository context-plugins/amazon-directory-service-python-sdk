from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeUpdateDirectoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeUpdateDirectoryError:
    def map(self, status_code: int, content: bytes) -> DescribeUpdateDirectoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_update_directory_error_mapper: Final[
    ErrorMapper[DescribeUpdateDirectoryErrorBody]
] = _DescribeUpdateDirectoryError()
