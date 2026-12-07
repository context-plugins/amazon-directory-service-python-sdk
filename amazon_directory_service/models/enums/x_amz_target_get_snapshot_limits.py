from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSnapshotLimits(str, Enum):
    DIRECTORY_SERVICE_20150416_GET_SNAPSHOT_LIMITS = "DirectoryService_20150416.GetSnapshotLimits"

    __str__ = str.__str__


XAmzTargetGetSnapshotLimitsOrStr: TypeAlias = Annotated[
    XAmzTargetGetSnapshotLimits | str, open_enum_validator(XAmzTargetGetSnapshotLimits)
]
