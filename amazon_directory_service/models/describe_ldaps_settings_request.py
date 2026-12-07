from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_describe_ldaps_settings_request import TypeDescribeLdapsSettingsRequestOrStr


class DescribeLdapsSettingsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory."""

    type_: Optional[TypeDescribeLdapsSettingsRequestOrStr] = Field(default=UNSET, alias="Type")
    """The type of LDAP security to enable. Currently only the value Client is supported."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The type of next token used for pagination."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Specifies the number of items that should be displayed on one page."""


class DescribeLdapsSettingsRequestDict(TypedDict):
    directory_id: str
    type_: NotRequired[TypeDescribeLdapsSettingsRequestOrStr]
    next_token: NotRequired[str]
    limit: NotRequired[int]
