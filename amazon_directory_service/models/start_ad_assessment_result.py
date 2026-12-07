from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartAdAssessmentResult(SdkBaseModel):
    assessment_id: Optional[str] = Field(default=UNSET, alias="AssessmentId")
    """The unique identifier of the newly started directory assessment. Use this identifier to monitor assessment
    progress and retrieve results."""


class StartAdAssessmentResultDict(TypedDict):
    assessment_id: NotRequired[str]
