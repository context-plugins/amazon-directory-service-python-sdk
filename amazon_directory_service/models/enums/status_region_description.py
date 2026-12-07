from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRegionDescription(str, Enum):
    """The status of the replication process for the specified Region."""

    REQUESTED = "Requested"
    CREATING = "Creating"
    CREATED = "Created"
    ACTIVE = "Active"
    INOPERABLE = "Inoperable"
    IMPAIRED = "Impaired"
    RESTORING = "Restoring"
    RESTORE_FAILED = "RestoreFailed"
    DELETING = "Deleting"
    DELETED = "Deleted"
    FAILED = "Failed"
    UPDATING = "Updating"

    __str__ = str.__str__


StatusRegionDescriptionOrStr: TypeAlias = Annotated[
    StatusRegionDescription | str, open_enum_validator(StatusRegionDescription)
]
