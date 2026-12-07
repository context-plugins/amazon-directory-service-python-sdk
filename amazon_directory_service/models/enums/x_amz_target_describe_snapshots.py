from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSnapshots(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_SNAPSHOTS = "DirectoryService_20150416.DescribeSnapshots"

    __str__ = str.__str__


XAmzTargetDescribeSnapshotsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSnapshots | str, open_enum_validator(XAmzTargetDescribeSnapshots)
]
