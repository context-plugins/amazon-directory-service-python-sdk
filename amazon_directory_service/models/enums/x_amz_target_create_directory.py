from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_DIRECTORY = "DirectoryService_20150416.CreateDirectory"

    __str__ = str.__str__


XAmzTargetCreateDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetCreateDirectory | str, open_enum_validator(XAmzTargetCreateDirectory)
]
