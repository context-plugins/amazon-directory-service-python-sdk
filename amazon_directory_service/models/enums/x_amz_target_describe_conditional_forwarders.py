from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConditionalForwarders(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_CONDITIONAL_FORWARDERS = "DirectoryService_20150416.DescribeConditionalForwarders"

    __str__ = str.__str__


XAmzTargetDescribeConditionalForwardersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConditionalForwarders | str, open_enum_validator(XAmzTargetDescribeConditionalForwarders)
]
