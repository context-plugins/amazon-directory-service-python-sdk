from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateHybridAdResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the updated hybrid directory."""

    assessment_id: Optional[str] = Field(default=UNSET, alias="AssessmentId")
    """The identifier of the assessment performed to validate the update configuration. This assessment ensures the
    updated settings are compatible with your environment."""


class UpdateHybridAdResultDict(TypedDict):
    directory_id: NotRequired[str]
    assessment_id: NotRequired[str]
