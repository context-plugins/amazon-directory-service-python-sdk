from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUnshareDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_UNSHARE_DIRECTORY = "DirectoryService_20150416.UnshareDirectory"

    __str__ = str.__str__


XAmzTargetUnshareDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetUnshareDirectory | str, open_enum_validator(XAmzTargetUnshareDirectory)
]
