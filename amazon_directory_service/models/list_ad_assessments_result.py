from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_summary import AssessmentSummary, AssessmentSummaryDict


class ListAdAssessmentsResult(SdkBaseModel):
    assessments: Optional[list[AssessmentSummary]] = Field(default=UNSET, alias="Assessments")
    """A list of assessment summaries containing basic information about each directory assessment."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent request to
    retrieve the next set of items."""


class ListAdAssessmentsResultDict(TypedDict):
    assessments: NotRequired[list[AssessmentSummaryDict]]
    next_token: NotRequired[str]
