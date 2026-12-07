from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDirectoryDataAccessErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDirectoryDataAccessError:
    def map(self, status_code: int, content: bytes) -> DescribeDirectoryDataAccessErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_directory_data_access_error_mapper: Final[
    ErrorMapper[DescribeDirectoryDataAccessErrorBody]
] = _DescribeDirectoryDataAccessError()
