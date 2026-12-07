from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateLogSubscription(str, Enum):
    DIRECTORY_SERVICE_20150416_CREATE_LOG_SUBSCRIPTION = "DirectoryService_20150416.CreateLogSubscription"

    __str__ = str.__str__


XAmzTargetCreateLogSubscriptionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateLogSubscription | str, open_enum_validator(XAmzTargetCreateLogSubscription)
]
