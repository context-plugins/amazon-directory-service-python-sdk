from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkTypeCreateMicrosoftAdRequest(str, Enum):
    """The network type for your domain. The default value is IPv4 or IPv6 based on the provided subnet capabilities."""

    DUAL_STACK = "Dual-stack"
    I_PV4 = "IPv4"
    I_PV6 = "IPv6"

    __str__ = str.__str__


NetworkTypeCreateMicrosoftAdRequestOrStr: TypeAlias = Annotated[
    NetworkTypeCreateMicrosoftAdRequest | str, open_enum_validator(NetworkTypeCreateMicrosoftAdRequest)
]
