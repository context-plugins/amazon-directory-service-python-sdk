from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeDirectoryDescription(str, Enum):
    """The network type of the directory."""

    DUAL_STACK = "Dual-stack"
    I_PV4 = "IPv4"
    I_PV6 = "IPv6"

    __str__ = str.__str__


NetworkTypeDirectoryDescriptionOrStr: TypeAlias = Annotated[
    NetworkTypeDirectoryDescription | str, open_enum_validator(NetworkTypeDirectoryDescription)
]
