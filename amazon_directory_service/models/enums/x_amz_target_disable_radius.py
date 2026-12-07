from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableRadius(str, Enum):
    DIRECTORY_SERVICE_20150416_DISABLE_RADIUS = "DirectoryService_20150416.DisableRadius"

    __str__ = str.__str__


XAmzTargetDisableRadiusOrStr: TypeAlias = Annotated[
    XAmzTargetDisableRadius | str, open_enum_validator(XAmzTargetDisableRadius)
]
