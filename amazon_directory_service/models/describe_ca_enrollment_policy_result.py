from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ca_enrollment_policy_status import CaEnrollmentPolicyStatusOrStr


class DescribeCaEnrollmentPolicyResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory associated with this CA enrollment policy."""

    pca_connector_arn: Optional[str] = Field(default=UNSET, alias="PcaConnectorArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Private Certificate Authority (PCA) connector that is
    configured for automatic certificate enrollment in this directory."""

    ca_enrollment_policy_status: Optional[CaEnrollmentPolicyStatusOrStr] = Field(
        default=UNSET, alias="CaEnrollmentPolicyStatus"
    )
    """The current status of the CA enrollment policy. This indicates if automatic certificate enrollment is currently
    active, inactive, or in a transitional state. Valid values: IN_PROGRESS - The policy is being activated T SUCCESS -
    The policy is active and automatic certificate enrollment is operational FAILED - The policy activation or
    deactivation failed DISABLING - The policy is being deactivated DISABLED - The policy is inactive and automatic
    certificate enrollment is not available IMPAIRED - Network connectivity is impaired."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time when the CA enrollment policy was last modified or updated."""

    ca_enrollment_policy_status_reason: Optional[str] = Field(default=UNSET, alias="CaEnrollmentPolicyStatusReason")
    """Additional information explaining the current status of the CA enrollment policy, particularly useful when the
    policy is in an error or transitional state."""


class DescribeCaEnrollmentPolicyResultDict(TypedDict):
    directory_id: NotRequired[str]
    pca_connector_arn: NotRequired[str]
    ca_enrollment_policy_status: NotRequired[CaEnrollmentPolicyStatusOrStr]
    last_updated_date_time: NotRequired[RFC3339DateTime]
    ca_enrollment_policy_status_reason: NotRequired[str]
