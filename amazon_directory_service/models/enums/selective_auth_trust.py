from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectiveAuthTrust(str, Enum):
    """Current state of selective authentication for the trust."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


SelectiveAuthTrustOrStr: TypeAlias = Annotated[SelectiveAuthTrust | str, open_enum_validator(SelectiveAuthTrust)]
