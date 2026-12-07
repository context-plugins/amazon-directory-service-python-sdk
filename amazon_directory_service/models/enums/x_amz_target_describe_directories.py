from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDirectories(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORIES = "DirectoryService_20150416.DescribeDirectories"

    __str__ = str.__str__


XAmzTargetDescribeDirectoriesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDirectories | str, open_enum_validator(XAmzTargetDescribeDirectories)
]
