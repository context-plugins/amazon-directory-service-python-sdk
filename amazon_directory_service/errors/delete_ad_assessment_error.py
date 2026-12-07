from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAdAssessmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAdAssessmentError:
    def map(self, status_code: int, content: bytes) -> DeleteAdAssessmentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_ad_assessment_error_mapper: Final[ErrorMapper[DeleteAdAssessmentErrorBody]] = _DeleteAdAssessmentError()
