from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserSummary(SdkBaseModel):
    sid: str = Field(alias="SID")
    """The unique security identifier (SID) of the user."""

    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the user."""

    given_name: Optional[str] = Field(default=UNSET, alias="GivenName")
    """The first name of the user."""

    surname: Optional[str] = Field(default=UNSET, alias="Surname")
    """The last name of the user."""

    enabled: bool = Field(alias="Enabled")
    """Indicates whether the user account is active."""


class UserSummaryDict(TypedDict):
    sid: str
    sam_account_name: str
    given_name: NotRequired[str]
    surname: NotRequired[str]
    enabled: bool
