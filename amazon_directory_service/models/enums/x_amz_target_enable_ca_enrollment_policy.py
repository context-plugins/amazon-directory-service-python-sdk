from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableCaEnrollmentPolicy(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_CA_ENROLLMENT_POLICY = "DirectoryService_20150416.EnableCAEnrollmentPolicy"

    __str__ = str.__str__


XAmzTargetEnableCaEnrollmentPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetEnableCaEnrollmentPolicy | str, open_enum_validator(XAmzTargetEnableCaEnrollmentPolicy)
]
