from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDescribeClientAuthenticationSettingsRequest(str, Enum):
    """The type of client authentication for which to retrieve information. If no type is specified, a list of all
    client authentication types that are supported for the specified directory is retrieved."""

    SMART_CARD = "SmartCard"
    SMART_CARD_OR_PASSWORD = "SmartCardOrPassword"

    __str__ = str.__str__


TypeDescribeClientAuthenticationSettingsRequestOrStr: TypeAlias = Annotated[
    TypeDescribeClientAuthenticationSettingsRequest | str,
    open_enum_validator(TypeDescribeClientAuthenticationSettingsRequest),
]
