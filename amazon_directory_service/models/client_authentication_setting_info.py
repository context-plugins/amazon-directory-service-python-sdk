from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.type_client_authentication_setting_info import TypeClientAuthenticationSettingInfoOrStr


class ClientAuthenticationSettingInfo(SdkBaseModel):
    type_: Optional[TypeClientAuthenticationSettingInfoOrStr] = Field(default=UNSET, alias="Type")
    """The type of client authentication for the specified directory. If no type is specified, a list of all client
    authentication types that are supported for the directory is retrieved."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Whether the client authentication type is enabled or disabled for the specified directory."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time when the status of the client authentication type was last updated."""


class ClientAuthenticationSettingInfoDict(TypedDict):
    type_: NotRequired[TypeClientAuthenticationSettingInfoOrStr]
    status: NotRequired[StatusOrStr]
    last_updated_date_time: NotRequired[RFC3339DateTime]
