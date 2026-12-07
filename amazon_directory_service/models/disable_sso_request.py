from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableSsoRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to disable single-sign on."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The username of an alternate account to use to disable single-sign on. This is only used for AD Connector
    directories. This account must have privileges to remove a service principal name. If the AD Connector service
    account does not have privileges to remove a service principal name, you can specify an alternate account with the
    UserName and Password parameters. These credentials are only used to disable single sign-on and are not stored by
    the service. The AD Connector service account is not changed."""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    """The password of an alternate account to use to disable single-sign on. This is only used for AD Connector
    directories. For more information, see the UserName parameter."""


class DisableSsoRequestDict(TypedDict):
    directory_id: str
    user_name: NotRequired[str]
    password: NotRequired[str]
