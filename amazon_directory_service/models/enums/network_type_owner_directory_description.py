from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeOwnerDirectoryDescription(str, Enum):
    """Network type of the directory in the directory owner account."""

    DUAL_STACK = "Dual-stack"
    I_PV4 = "IPv4"
    I_PV6 = "IPv6"

    __str__ = str.__str__


NetworkTypeOwnerDirectoryDescriptionOrStr: TypeAlias = Annotated[
    NetworkTypeOwnerDirectoryDescription | str, open_enum_validator(NetworkTypeOwnerDirectoryDescription)
]
