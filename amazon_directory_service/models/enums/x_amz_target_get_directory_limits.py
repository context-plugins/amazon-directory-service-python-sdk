from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDirectoryLimits(str, Enum):
    DIRECTORY_SERVICE_20150416_GET_DIRECTORY_LIMITS = "DirectoryService_20150416.GetDirectoryLimits"

    __str__ = str.__str__


XAmzTargetGetDirectoryLimitsOrStr: TypeAlias = Annotated[
    XAmzTargetGetDirectoryLimits | str, open_enum_validator(XAmzTargetGetDirectoryLimits)
]
