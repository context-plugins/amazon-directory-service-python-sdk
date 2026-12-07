from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeLdapsSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeLdapsSettingsError:
    def map(self, status_code: int, content: bytes) -> DescribeLdapsSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_ldaps_settings_error_mapper: Final[ErrorMapper[DescribeLdapsSettingsErrorBody]] = _DescribeLdapsSettingsError()
