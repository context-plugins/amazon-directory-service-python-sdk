from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """Whether the client authentication type is enabled or disabled for the specified directory."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
