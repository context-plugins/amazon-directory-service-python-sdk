from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRegions(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_REGIONS = "DirectoryService_20150416.DescribeRegions"

    __str__ = str.__str__


XAmzTargetDescribeRegionsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRegions | str, open_enum_validator(XAmzTargetDescribeRegions)
]
