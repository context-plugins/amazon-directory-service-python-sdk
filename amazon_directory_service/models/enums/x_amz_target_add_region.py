from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddRegion(str, Enum):
    DIRECTORY_SERVICE_20150416_ADD_REGION = "DirectoryService_20150416.AddRegion"

    __str__ = str.__str__


XAmzTargetAddRegionOrStr: TypeAlias = Annotated[XAmzTargetAddRegion | str, open_enum_validator(XAmzTargetAddRegion)]
