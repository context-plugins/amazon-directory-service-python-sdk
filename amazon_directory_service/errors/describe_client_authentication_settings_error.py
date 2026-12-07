from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeClientAuthenticationSettingsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeClientAuthenticationSettingsError:
    def map(self, status_code: int, content: bytes) -> DescribeClientAuthenticationSettingsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_client_authentication_settings_error_mapper: Final[
    ErrorMapper[DescribeClientAuthenticationSettingsErrorBody]
] = _DescribeClientAuthenticationSettingsError()
