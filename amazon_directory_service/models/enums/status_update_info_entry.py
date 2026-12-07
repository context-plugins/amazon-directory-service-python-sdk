from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateInfoEntry(str, Enum):
    """The status of the update performed on the directory."""

    UPDATED = "Updated"
    UPDATING = "Updating"
    UPDATE_FAILED = "UpdateFailed"

    __str__ = str.__str__


StatusUpdateInfoEntryOrStr: TypeAlias = Annotated[
    StatusUpdateInfoEntry | str, open_enum_validator(StatusUpdateInfoEntry)
]
