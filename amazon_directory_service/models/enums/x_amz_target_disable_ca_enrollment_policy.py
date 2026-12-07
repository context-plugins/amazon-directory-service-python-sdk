from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableCaEnrollmentPolicy(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_CA_ENROLLMENT_POLICY = "DirectoryService_20150416.DisableCAEnrollmentPolicy"

    __str__ = str.__str__


XAmzTargetDisableCaEnrollmentPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetDisableCaEnrollmentPolicy | str, open_enum_validator(XAmzTargetDisableCaEnrollmentPolicy)
]
