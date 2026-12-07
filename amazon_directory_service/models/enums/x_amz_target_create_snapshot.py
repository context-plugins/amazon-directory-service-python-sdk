from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateSnapshot(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_SNAPSHOT = "DirectoryService_20150416.CreateSnapshot"

    __str__ = str.__str__


XAmzTargetCreateSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetCreateSnapshot | str, open_enum_validator(XAmzTargetCreateSnapshot)
]
