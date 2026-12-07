from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListIpRoutesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListIpRoutesError:
    def map(self, status_code: int, content: bytes) -> ListIpRoutesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_ip_routes_error_mapper: Final[ErrorMapper[ListIpRoutesErrorBody]] = _ListIpRoutesError()
