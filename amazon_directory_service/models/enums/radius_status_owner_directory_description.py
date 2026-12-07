from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RadiusStatusOwnerDirectoryDescription(str, Enum):
    """The status of the RADIUS server."""

    CREATING = "Creating"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


RadiusStatusOwnerDirectoryDescriptionOrStr: TypeAlias = Annotated[
    RadiusStatusOwnerDirectoryDescription | str, open_enum_validator(RadiusStatusOwnerDirectoryDescription)
]
