from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_event_topic import StatusEventTopicOrStr


class EventTopic(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The Directory ID of an Directory Service directory that will publish status messages to an Amazon SNS topic."""

    topic_name: Optional[str] = Field(default=UNSET, alias="TopicName")
    """The name of an Amazon SNS topic the receives status messages from the directory."""

    topic_arn: Optional[str] = Field(default=UNSET, alias="TopicArn")
    """The Amazon SNS topic ARN (Amazon Resource Name)."""

    created_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDateTime")
    """The date and time of when you associated your directory with the Amazon SNS topic."""

    status: Optional[StatusEventTopicOrStr] = Field(default=UNSET, alias="Status")
    """The topic registration status."""


class EventTopicDict(TypedDict):
    directory_id: NotRequired[str]
    topic_name: NotRequired[str]
    topic_arn: NotRequired[str]
    created_date_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusEventTopicOrStr]
