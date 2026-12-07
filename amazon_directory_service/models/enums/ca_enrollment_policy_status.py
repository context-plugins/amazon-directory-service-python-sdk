from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CaEnrollmentPolicyStatus(str, Enum):
    """The current status of the CA enrollment policy. This indicates if automatic certificate enrollment is currently
    active, inactive, or in a transitional state. Valid values: IN_PROGRESS - The policy is being activated T SUCCESS -
    The policy is active and automatic certificate enrollment is operational FAILED - The policy activation or
    deactivation failed DISABLING - The policy is being deactivated DISABLED - The policy is inactive and automatic
    certificate enrollment is not available IMPAIRED - Network connectivity is impaired."""

    IN_PROGRESS = "InProgress"
    SUCCESS = "Success"
    FAILED = "Failed"
    DISABLING = "Disabling"
    DISABLED = "Disabled"
    IMPAIRED = "Impaired"

    __str__ = str.__str__


CaEnrollmentPolicyStatusOrStr: TypeAlias = Annotated[
    CaEnrollmentPolicyStatus | str, open_enum_validator(CaEnrollmentPolicyStatus)
]
