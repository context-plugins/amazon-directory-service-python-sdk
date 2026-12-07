from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateLogSubscriptionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the directory to which you want to subscribe and receive real-time logs to your specified
    CloudWatch log group."""

    log_group_name: str = Field(alias="LogGroupName")
    """The name of the CloudWatch log group where the real-time domain controller logs are forwarded."""


class CreateLogSubscriptionRequestDict(TypedDict):
    directory_id: str
    log_group_name: str
