from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeCreateDirectoryRequest(str, Enum):
    """The network type for your directory. Simple AD supports IPv4 and Dual-stack only."""

    DUAL_STACK = "Dual-stack"
    I_PV4 = "IPv4"
    I_PV6 = "IPv6"

    __str__ = str.__str__


NetworkTypeCreateDirectoryRequestOrStr: TypeAlias = Annotated[
    NetworkTypeCreateDirectoryRequest | str, open_enum_validator(NetworkTypeCreateDirectoryRequest)
]
