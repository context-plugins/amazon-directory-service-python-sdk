from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateNumberOfDomainControllersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateNumberOfDomainControllersError:
    def map(self, status_code: int, content: bytes) -> UpdateNumberOfDomainControllersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_number_of_domain_controllers_error_mapper: Final[
    ErrorMapper[UpdateNumberOfDomainControllersErrorBody]
] = _UpdateNumberOfDomainControllersError()
