from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConditionalForwarder(str, Enum):
    DIRECTORY_SERVICE_20150416_DELETE_CONDITIONAL_FORWARDER = "DirectoryService_20150416.DeleteConditionalForwarder"

    __str__ = str.__str__


XAmzTargetDeleteConditionalForwarderOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConditionalForwarder | str, open_enum_validator(XAmzTargetDeleteConditionalForwarder)
]
