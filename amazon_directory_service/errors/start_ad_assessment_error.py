from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartAdAssessmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartAdAssessmentError:
    def map(self, status_code: int, content: bytes) -> StartAdAssessmentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_ad_assessment_error_mapper: Final[ErrorMapper[StartAdAssessmentErrorBody]] = _StartAdAssessmentError()
