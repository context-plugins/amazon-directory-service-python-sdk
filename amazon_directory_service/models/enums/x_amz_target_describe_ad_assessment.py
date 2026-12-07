from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeAdAssessment(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_AD_ASSESSMENT = "DirectoryService_20150416.DescribeADAssessment"

    __str__ = str.__str__


XAmzTargetDescribeAdAssessmentOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeAdAssessment | str, open_enum_validator(XAmzTargetDescribeAdAssessment)
]
