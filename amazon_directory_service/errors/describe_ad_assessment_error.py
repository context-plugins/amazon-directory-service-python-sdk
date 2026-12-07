from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeAdAssessmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeAdAssessmentError:
    def map(self, status_code: int, content: bytes) -> DescribeAdAssessmentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_ad_assessment_error_mapper: Final[ErrorMapper[DescribeAdAssessmentErrorBody]] = _DescribeAdAssessmentError()
