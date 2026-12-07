from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateConditionalForwarder(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_CONDITIONAL_FORWARDER = "DirectoryService_20150416.CreateConditionalForwarder"

    __str__ = str.__str__


XAmzTargetCreateConditionalForwarderOrStr: TypeAlias = Annotated[
    XAmzTargetCreateConditionalForwarder | str, open_enum_validator(XAmzTargetCreateConditionalForwarder)
]
