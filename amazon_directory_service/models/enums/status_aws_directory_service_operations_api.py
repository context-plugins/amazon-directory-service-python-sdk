from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsDirectoryServiceOperationsApi(str, Enum):
    """The current status of the update activity. Valid values include UPDATED, UPDATING, and UPDATE_FAILED."""

    UPDATED = "Updated"
    UPDATING = "Updating"
    UPDATE_FAILED = "UpdateFailed"

    __str__ = str.__str__


StatusAwsDirectoryServiceOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsDirectoryServiceOperationsApi | str, open_enum_validator(StatusAwsDirectoryServiceOperationsApi)
]
