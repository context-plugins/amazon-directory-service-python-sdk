from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDomainControllersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDomainControllersError:
    def map(self, status_code: int, content: bytes) -> DescribeDomainControllersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_domain_controllers_error_mapper: Final[
    ErrorMapper[DescribeDomainControllersErrorBody]
] = _DescribeDomainControllersError()
