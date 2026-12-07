from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListAdAssessments(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_AD_ASSESSMENTS = "DirectoryService_20150416.ListADAssessments"

    __str__ = str.__str__


XAmzTargetListAdAssessmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListAdAssessments | str, open_enum_validator(XAmzTargetListAdAssessments)
]
