from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment import Assessment, AssessmentDict
from .assessment_report import AssessmentReport, AssessmentReportDict


class DescribeAdAssessmentResult(SdkBaseModel):
    assessment: Optional[Assessment] = Field(default=UNSET, alias="Assessment")
    assessment_reports: Optional[list[AssessmentReport]] = Field(default=UNSET, alias="AssessmentReports")
    """A list of assessment reports containing validation results for each domain controller and test category. Each
    report includes specific validation details and outcomes."""


class DescribeAdAssessmentResultDict(TypedDict):
    assessment: NotRequired[AssessmentDict]
    assessment_reports: NotRequired[list[AssessmentReportDict]]
