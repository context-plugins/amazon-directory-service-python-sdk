from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddIpRoutesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddIpRoutesError:
    def map(self, status_code: int, content: bytes) -> AddIpRoutesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_ip_routes_error_mapper: Final[ErrorMapper[AddIpRoutesErrorBody]] = _AddIpRoutesError()
