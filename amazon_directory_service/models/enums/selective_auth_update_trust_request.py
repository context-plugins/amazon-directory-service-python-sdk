from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SelectiveAuthUpdateTrustRequest(str, Enum):
    """Updates selective authentication for the trust."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


SelectiveAuthUpdateTrustRequestOrStr: TypeAlias = Annotated[
    SelectiveAuthUpdateTrustRequest | str, open_enum_validator(SelectiveAuthUpdateTrustRequest)
]
