from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveRegion(str, Enum):
    DIRECTORY_SERVICE_20150416_REMOVE_REGION = "DirectoryService_20150416.RemoveRegion"

    __str__ = str.__str__


XAmzTargetRemoveRegionOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveRegion | str, open_enum_validator(XAmzTargetRemoveRegion)
]
