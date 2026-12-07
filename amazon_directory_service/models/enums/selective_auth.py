from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectiveAuth(str, Enum):
    """Optional parameter to enable selective authentication for the trust."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


SelectiveAuthOrStr: TypeAlias = Annotated[SelectiveAuth | str, open_enum_validator(SelectiveAuth)]
