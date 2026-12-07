from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterEventTopicRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The Directory ID that will publish status messages to the Amazon SNS topic."""

    topic_name: str = Field(alias="TopicName")
    """The Amazon SNS topic name to which the directory will publish status messages. This Amazon SNS topic must be in
    the same region as the specified Directory ID."""


class RegisterEventTopicRequestDict(TypedDict):
    directory_id: str
    topic_name: str
