from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_enable_client_authentication_request import TypeEnableClientAuthenticationRequestOrStr


class EnableClientAuthenticationRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the specified directory."""

    type_: TypeEnableClientAuthenticationRequestOrStr = Field(alias="Type")
    """The type of client authentication to enable. Currently only the value SmartCard is supported. Smart card
    authentication in AD Connector requires that you enable Kerberos Constrained Delegation for the Service User to the
    LDAP service in your self-managed AD."""


class EnableClientAuthenticationRequestDict(TypedDict):
    directory_id: str
    type_: TypeEnableClientAuthenticationRequestOrStr
