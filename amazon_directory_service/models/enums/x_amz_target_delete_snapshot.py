from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSnapshot(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_SNAPSHOT = "DirectoryService_20150416.DeleteSnapshot"

    __str__ = str.__str__


XAmzTargetDeleteSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSnapshot | str, open_enum_validator(XAmzTargetDeleteSnapshot)
]
