from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRestoreFromSnapshot(str, Enum):
    DIRECTORY_SERVICE_20150416_RESTORE_FROM_SNAPSHOT = "DirectoryService_20150416.RestoreFromSnapshot"

    __str__ = str.__str__


XAmzTargetRestoreFromSnapshotOrStr: TypeAlias = Annotated[
    XAmzTargetRestoreFromSnapshot | str, open_enum_validator(XAmzTargetRestoreFromSnapshot)
]
