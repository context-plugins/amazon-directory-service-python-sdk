from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RequestDetailedStatus(str, Enum):
    REQUESTED = "Requested"
    UPDATING = "Updating"
    UPDATED = "Updated"
    FAILED = "Failed"
    DEFAULT = "Default"

    __str__ = str.__str__


RequestDetailedStatusOrStr: TypeAlias = Annotated[
    RequestDetailedStatus | str, open_enum_validator(RequestDetailedStatus)
]
