from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assessment_validation import AssessmentValidation, AssessmentValidationDict


class AssessmentReport(SdkBaseModel):
    domain_controller_ip: Optional[str] = Field(default=UNSET, alias="DomainControllerIp")
    """The IP address of the domain controller that was tested during the assessment."""

    validations: Optional[list[AssessmentValidation]] = Field(default=UNSET, alias="Validations")
    """A list of validation results for different test categories performed against this domain controller."""


class AssessmentReportDict(TypedDict):
    domain_controller_ip: NotRequired[str]
    validations: NotRequired[list[AssessmentValidationDict]]
