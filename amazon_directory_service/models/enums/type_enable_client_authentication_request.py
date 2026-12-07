from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEnableClientAuthenticationRequest(str, Enum):
    """The type of client authentication to enable. Currently only the value SmartCard is supported. Smart card
    authentication in AD Connector requires that you enable Kerberos Constrained Delegation for the Service User to the
    LDAP service in your self-managed AD."""

    SMART_CARD = "SmartCard"
    SMART_CARD_OR_PASSWORD = "SmartCardOrPassword"

    __str__ = str.__str__


TypeEnableClientAuthenticationRequestOrStr: TypeAlias = Annotated[
    TypeEnableClientAuthenticationRequest | str, open_enum_validator(TypeEnableClientAuthenticationRequest)
]
