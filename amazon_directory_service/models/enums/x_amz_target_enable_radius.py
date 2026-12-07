from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableRadius(str, Enum):
    DIRECTORY_SERVICE_20150416_ENABLE_RADIUS = "DirectoryService_20150416.EnableRadius"

    __str__ = str.__str__


XAmzTargetEnableRadiusOrStr: TypeAlias = Annotated[
    XAmzTargetEnableRadius | str, open_enum_validator(XAmzTargetEnableRadius)
]
