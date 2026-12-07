from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterEventTopic(str, Enum):
    DIRECTORY_SERVICE_20150416_DEREGISTER_EVENT_TOPIC = "DirectoryService_20150416.DeregisterEventTopic"

    __str__ = str.__str__


XAmzTargetDeregisterEventTopicOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterEventTopic | str, open_enum_validator(XAmzTargetDeregisterEventTopic)
]
