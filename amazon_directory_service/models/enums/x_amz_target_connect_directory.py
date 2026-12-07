from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetConnectDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_CONNECT_DIRECTORY = "DirectoryService_20150416.ConnectDirectory"

    __str__ = str.__str__


XAmzTargetConnectDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetConnectDirectory | str, open_enum_validator(XAmzTargetConnectDirectory)
]
