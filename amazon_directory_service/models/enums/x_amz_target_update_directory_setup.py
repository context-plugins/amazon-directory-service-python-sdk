from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateDirectorySetup(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_DIRECTORY_SETUP = "DirectoryService_20150416.UpdateDirectorySetup"

    __str__ = str.__str__


XAmzTargetUpdateDirectorySetupOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateDirectorySetup | str, open_enum_validator(XAmzTargetUpdateDirectorySetup)
]
