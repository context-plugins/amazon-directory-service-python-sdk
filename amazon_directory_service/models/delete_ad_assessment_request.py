from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteAdAssessmentRequest(SdkBaseModel):
    assessment_id: str = Field(alias="AssessmentId")
    """The unique identifier of the directory assessment to delete."""


class DeleteAdAssessmentRequestDict(TypedDict):
    assessment_id: str
