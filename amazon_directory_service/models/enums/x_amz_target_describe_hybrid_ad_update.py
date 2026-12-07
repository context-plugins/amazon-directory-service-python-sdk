from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeHybridAdUpdate(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_HYBRID_AD_UPDATE = "DirectoryService_20150416.DescribeHybridADUpdate"

    __str__ = str.__str__


XAmzTargetDescribeHybridAdUpdateOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeHybridAdUpdate | str, open_enum_validator(XAmzTargetDescribeHybridAdUpdate)
]
