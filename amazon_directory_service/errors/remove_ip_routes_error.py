from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveIpRoutesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveIpRoutesError:
    def map(self, status_code: int, content: bytes) -> RemoveIpRoutesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_ip_routes_error_mapper: Final[ErrorMapper[RemoveIpRoutesErrorBody]] = _RemoveIpRoutesError()
