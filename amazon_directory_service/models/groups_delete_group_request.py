from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupsDeleteGroupRequest(SdkBaseModel):
    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple
    identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request
    that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the
    request succeeds, any future uses of that token will be idempotent for another 8 hours. If you submit a request with
    the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service
    Data returns an Confli"""


class GroupsDeleteGroupRequestDict(TypedDict):
    sam_account_name: str
    client_token: NotRequired[str]
