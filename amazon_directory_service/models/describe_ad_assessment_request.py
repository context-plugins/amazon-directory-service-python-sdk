from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAdAssessmentRequest(SdkBaseModel):
    assessment_id: str = Field(alias="AssessmentId")
    """The identifier of the directory assessment to describe."""


class DescribeAdAssessmentRequestDict(TypedDict):
    assessment_id: str
