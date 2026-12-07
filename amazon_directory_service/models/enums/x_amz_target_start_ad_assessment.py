from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartAdAssessment(str, Enum):
    DIRECTORY_SERVICE_20150416_START_AD_ASSESSMENT = "DirectoryService_20150416.StartADAssessment"

    __str__ = str.__str__


XAmzTargetStartAdAssessmentOrStr: TypeAlias = Annotated[
    XAmzTargetStartAdAssessment | str, open_enum_validator(XAmzTargetStartAdAssessment)
]
