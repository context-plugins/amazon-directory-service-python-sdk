from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRejectSharedDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_REJECT_SHARED_DIRECTORY = "DirectoryService_20150416.RejectSharedDirectory"

    __str__ = str.__str__


XAmzTargetRejectSharedDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetRejectSharedDirectory | str, open_enum_validator(XAmzTargetRejectSharedDirectory)
]
