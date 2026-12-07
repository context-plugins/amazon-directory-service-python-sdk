from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDomainController(str, Enum):
    """The status of the domain controller."""

    CREATING = "Creating"
    ACTIVE = "Active"
    IMPAIRED = "Impaired"
    RESTORING = "Restoring"
    DELETING = "Deleting"
    DELETED = "Deleted"
    FAILED = "Failed"
    UPDATING = "Updating"

    __str__ = str.__str__


StatusDomainControllerOrStr: TypeAlias = Annotated[
    StatusDomainController | str, open_enum_validator(StatusDomainController)
]
