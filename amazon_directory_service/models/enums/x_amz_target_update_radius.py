from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRadius(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_RADIUS = "DirectoryService_20150416.UpdateRadius"

    __str__ = str.__str__


XAmzTargetUpdateRadiusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRadius | str, open_enum_validator(XAmzTargetUpdateRadius)
]
