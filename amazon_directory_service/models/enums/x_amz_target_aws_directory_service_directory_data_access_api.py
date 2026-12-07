from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_DIRECTORY_DATA_ACCESS = "DirectoryService_20150416.DescribeDirectoryDataAccess"

    __str__ = str.__str__


XAmzTargetAwsDirectoryServiceDirectoryDataAccessApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi | str,
    open_enum_validator(XAmzTargetAwsDirectoryServiceDirectoryDataAccessApi),
]
