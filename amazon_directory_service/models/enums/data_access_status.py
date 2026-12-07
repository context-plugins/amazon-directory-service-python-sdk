from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataAccessStatus(str, Enum):
    """The current status of data access through the Directory Service Data API."""

    DISABLED = "Disabled"
    DISABLING = "Disabling"
    ENABLED = "Enabled"
    ENABLING = "Enabling"
    FAILED = "Failed"

    __str__ = str.__str__


DataAccessStatusOrStr: TypeAlias = Annotated[DataAccessStatus | str, open_enum_validator(DataAccessStatus)]
