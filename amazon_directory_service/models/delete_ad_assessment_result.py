from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteAdAssessmentResult(SdkBaseModel):
    assessment_id: Optional[str] = Field(default=UNSET, alias="AssessmentId")
    """The unique identifier of the deleted directory assessment."""


class DeleteAdAssessmentResultDict(TypedDict):
    assessment_id: NotRequired[str]
