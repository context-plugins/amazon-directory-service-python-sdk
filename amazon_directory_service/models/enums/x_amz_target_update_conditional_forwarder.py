from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateConditionalForwarder(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_CONDITIONAL_FORWARDER = "DirectoryService_20150416.UpdateConditionalForwarder"

    __str__ = str.__str__


XAmzTargetUpdateConditionalForwarderOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateConditionalForwarder | str, open_enum_validator(XAmzTargetUpdateConditionalForwarder)
]
