from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RadiusStatus(str, Enum):
    """The status of the RADIUS MFA server connection."""

    CREATING = "Creating"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


RadiusStatusOrStr: TypeAlias = Annotated[RadiusStatus | str, open_enum_validator(RadiusStatus)]
