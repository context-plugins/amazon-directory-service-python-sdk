from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisableSsoErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisableSsoError:
    def map(self, status_code: int, content: bytes) -> DisableSsoErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disable_sso_error_mapper: Final[ErrorMapper[DisableSsoErrorBody]] = _DisableSsoError()
