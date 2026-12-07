from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeSettingsRequest(str, Enum):
    """The status of the directory settings for which to retrieve information."""

    REQUESTED = "Requested"
    UPDATING = "Updating"
    UPDATED = "Updated"
    FAILED = "Failed"
    DEFAULT = "Default"

    __str__ = str.__str__


StatusDescribeSettingsRequestOrStr: TypeAlias = Annotated[
    StatusDescribeSettingsRequest | str, open_enum_validator(StatusDescribeSettingsRequest)
]
