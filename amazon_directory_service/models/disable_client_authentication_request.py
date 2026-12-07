from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_disable_client_authentication_request import TypeDisableClientAuthenticationRequestOrStr


class DisableClientAuthenticationRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory"""

    type_: TypeDisableClientAuthenticationRequestOrStr = Field(alias="Type")
    """The type of client authentication to disable. Currently the only parameter "SmartCard" is supported."""


class DisableClientAuthenticationRequestDict(TypedDict):
    directory_id: str
    type_: TypeDisableClientAuthenticationRequestOrStr
