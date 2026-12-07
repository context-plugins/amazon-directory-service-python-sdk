from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDisableClientAuthenticationRequest(str, Enum):
    """The type of client authentication to disable. Currently the only parameter "SmartCard" is supported."""

    SMART_CARD = "SmartCard"
    SMART_CARD_OR_PASSWORD = "SmartCardOrPassword"

    __str__ = str.__str__


TypeDisableClientAuthenticationRequestOrStr: TypeAlias = Annotated[
    TypeDisableClientAuthenticationRequest | str, open_enum_validator(TypeDisableClientAuthenticationRequest)
]
