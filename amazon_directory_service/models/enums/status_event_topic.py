from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEventTopic(str, Enum):
    """The topic registration status."""

    REGISTERED = "Registered"
    TOPIC_NOT_FOUND = "Topic not found"
    FAILED = "Failed"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusEventTopicOrStr: TypeAlias = Annotated[StatusEventTopic | str, open_enum_validator(StatusEventTopic)]
