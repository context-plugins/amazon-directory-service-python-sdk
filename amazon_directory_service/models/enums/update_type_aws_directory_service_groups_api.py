from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateTypeAwsDirectoryServiceGroupsApi(str, Enum):
    """The type of update to be performed. If no value exists for the attribute, use ADD. Otherwise, use REPLACE to
    change an attribute value or REMOVE to clear the attribute value."""

    ADD = "ADD"
    REPLACE = "REPLACE"
    REMOVE = "REMOVE"

    __str__ = str.__str__


UpdateTypeAwsDirectoryServiceGroupsApiOrStr: TypeAlias = Annotated[
    UpdateTypeAwsDirectoryServiceGroupsApi | str, open_enum_validator(UpdateTypeAwsDirectoryServiceGroupsApi)
]
