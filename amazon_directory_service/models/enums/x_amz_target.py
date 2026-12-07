from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_AD_ASSESSMENT = "DirectoryService_20150416.DeleteADAssessment"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
