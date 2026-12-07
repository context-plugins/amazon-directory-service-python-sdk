from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeNetworkUpdateSettings(str, Enum):
    """The target network type for the directory update."""

    DUAL_STACK = "Dual-stack"
    I_PV4 = "IPv4"
    I_PV6 = "IPv6"

    __str__ = str.__str__


NetworkTypeNetworkUpdateSettingsOrStr: TypeAlias = Annotated[
    NetworkTypeNetworkUpdateSettings | str, open_enum_validator(NetworkTypeNetworkUpdateSettings)
]
