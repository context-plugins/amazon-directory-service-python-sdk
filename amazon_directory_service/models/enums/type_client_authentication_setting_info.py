from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeClientAuthenticationSettingInfo(str, Enum):
    """The type of client authentication for the specified directory. If no type is specified, a list of all client
    authentication types that are supported for the directory is retrieved."""

    SMART_CARD = "SmartCard"
    SMART_CARD_OR_PASSWORD = "SmartCardOrPassword"

    __str__ = str.__str__


TypeClientAuthenticationSettingInfoOrStr: TypeAlias = Annotated[
    TypeClientAuthenticationSettingInfo | str, open_enum_validator(TypeClientAuthenticationSettingInfo)
]
