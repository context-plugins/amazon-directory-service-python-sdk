from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSharedDirectories(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_SHARED_DIRECTORIES = "DirectoryService_20150416.DescribeSharedDirectories"

    __str__ = str.__str__


XAmzTargetDescribeSharedDirectoriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSharedDirectories | str, open_enum_validator(XAmzTargetDescribeSharedDirectories)
]
