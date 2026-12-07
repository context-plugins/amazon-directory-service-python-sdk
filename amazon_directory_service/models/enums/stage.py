from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Stage(str, Enum):
    """The current stage of the directory."""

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


StageOrStr: TypeAlias = Annotated[Stage | str, open_enum_validator(Stage)]
