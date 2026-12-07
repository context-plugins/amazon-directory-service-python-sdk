from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSnapshot(str, Enum):
    """The snapshot status."""

    CREATING = "Creating"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusSnapshotOrStr: TypeAlias = Annotated[StatusSnapshot | str, open_enum_validator(StatusSnapshot)]
