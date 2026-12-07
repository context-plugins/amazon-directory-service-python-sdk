from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResetUserPasswordRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the Managed Microsoft AD or Simple AD directory in which the user resides."""

    user_name: str = Field(alias="UserName")
    """The user name of the user whose password will be reset."""

    new_password: str = Field(alias="NewPassword")
    """The new password that will be reset."""


class ResetUserPasswordRequestDict(TypedDict):
    directory_id: str
    user_name: str
    new_password: str
