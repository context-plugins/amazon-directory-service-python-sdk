from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_topic import EventTopic, EventTopicDict


class DescribeEventTopicsResult(SdkBaseModel):
    event_topics: Optional[list[EventTopic]] = Field(default=UNSET, alias="EventTopics")
    """A list of Amazon SNS topic names that receive status messages from the specified Directory ID."""


class DescribeEventTopicsResultDict(TypedDict):
    event_topics: NotRequired[list[EventTopicDict]]
