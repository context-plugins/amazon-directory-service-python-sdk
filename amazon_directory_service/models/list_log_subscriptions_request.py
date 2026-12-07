from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListLogSubscriptionsRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """If a DirectoryID is provided, lists only the log subscription associated with that directory. If no DirectoryId
    is provided, lists all log subscriptions associated with your Amazon Web Services account. If there are no log
    subscriptions for the Amazon Web Services account or the directory, an empty list will be returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items returned."""


class ListLogSubscriptionsRequestDict(TypedDict):
    directory_id: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
