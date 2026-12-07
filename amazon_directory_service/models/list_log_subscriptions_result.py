from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_subscription import LogSubscription, LogSubscriptionDict


class ListLogSubscriptionsResult(SdkBaseModel):
    log_subscriptions: Optional[list[LogSubscription]] = Field(default=UNSET, alias="LogSubscriptions")
    """A list of active LogSubscription objects for calling the Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return."""


class ListLogSubscriptionsResultDict(TypedDict):
    log_subscriptions: NotRequired[list[LogSubscriptionDict]]
    next_token: NotRequired[str]
