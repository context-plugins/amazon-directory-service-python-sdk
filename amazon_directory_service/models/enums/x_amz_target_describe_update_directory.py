from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeUpdateDirectory(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_UPDATE_DIRECTORY = "DirectoryService_20150416.DescribeUpdateDirectory"

    __str__ = str.__str__


XAmzTargetDescribeUpdateDirectoryOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeUpdateDirectory | str, open_enum_validator(XAmzTargetDescribeUpdateDirectory)
]
