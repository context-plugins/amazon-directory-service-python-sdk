from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_configuration import AssessmentConfiguration, AssessmentConfigurationDict


class StartAdAssessmentRequest(SdkBaseModel):
    assessment_configuration: Optional[AssessmentConfiguration] = Field(default=UNSET, alias="AssessmentConfiguration")
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory for which to perform the assessment. This should be an existing directory. If the
    assessment is not for an existing directory, this parameter should be omitted."""


class StartAdAssessmentRequestDict(TypedDict):
    assessment_configuration: NotRequired[AssessmentConfigurationDict]
    directory_id: NotRequired[str]
