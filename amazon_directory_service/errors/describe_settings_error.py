from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeSettingsError:
    def map(self, status_code: int, content: bytes) -> DescribeSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_settings_error_mapper: Final[ErrorMapper[DescribeSettingsErrorBody]] = _DescribeSettingsError()
