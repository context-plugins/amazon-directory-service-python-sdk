from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LogSubscription(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """Identifier (ID) of the directory that you want to associate with the log subscription."""

    log_group_name: Optional[str] = Field(default=UNSET, alias="LogGroupName")
    """The name of the log group."""

    subscription_created_date_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="SubscriptionCreatedDateTime"
    )
    """The date and time that the log subscription was created."""


class LogSubscriptionDict(TypedDict):
    directory_id: NotRequired[str]
    log_group_name: NotRequired[str]
    subscription_created_date_time: NotRequired[RFC3339DateTime]
