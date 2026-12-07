from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_DIRECTORY = "DirectoryService_20150416.DeleteDirectory"

    __str__ = str.__str__


XAmzTargetDeleteDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteDirectory | str, open_enum_validator(XAmzTargetDeleteDirectory)
]
