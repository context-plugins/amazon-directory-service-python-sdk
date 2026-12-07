from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAdAssessmentsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAdAssessmentsError:
    def map(self, status_code: int, content: bytes) -> ListAdAssessmentsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_ad_assessments_error_mapper: Final[ErrorMapper[ListAdAssessmentsErrorBody]] = _ListAdAssessmentsError()
