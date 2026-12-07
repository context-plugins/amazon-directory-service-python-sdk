from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_CA_ENROLLMENT_POLICY = "DirectoryService_20150416.DescribeCAEnrollmentPolicy"

    __str__ = str.__str__


XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi | str,
    open_enum_validator(XAmzTargetAwsDirectoryServiceCaEnrollmentPolicyApi),
]
