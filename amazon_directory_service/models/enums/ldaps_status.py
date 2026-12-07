from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LdapsStatus(str, Enum):
    """The state of the LDAPS settings."""

    ENABLING = "Enabling"
    ENABLED = "Enabled"
    ENABLE_FAILED = "EnableFailed"
    DISABLED = "Disabled"

    __str__ = str.__str__


LdapsStatusOrStr: TypeAlias = Annotated[LdapsStatus | str, open_enum_validator(LdapsStatus)]
