from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SchemaExtensionStatus(str, Enum):
    """The current status of the schema extension."""

    INITIALIZING = "Initializing"
    CREATING_SNAPSHOT = "CreatingSnapshot"
    UPDATING_SCHEMA = "UpdatingSchema"
    REPLICATING = "Replicating"
    CANCEL_IN_PROGRESS = "CancelInProgress"
    ROLLBACK_IN_PROGRESS = "RollbackInProgress"
    CANCELLED = "Cancelled"
    FAILED = "Failed"
    COMPLETED = "Completed"

    __str__ = str.__str__


SchemaExtensionStatusOrStr: TypeAlias = Annotated[
    SchemaExtensionStatus | str, open_enum_validator(SchemaExtensionStatus)
]
