from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetShareDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_SHARE_DIRECTORY = "DirectoryService_20150416.ShareDirectory"

    __str__ = str.__str__


XAmzTargetShareDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetShareDirectory | str, open_enum_validator(XAmzTargetShareDirectory)
]
