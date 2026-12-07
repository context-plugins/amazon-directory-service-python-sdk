from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeregisterEventTopicRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The Directory ID to remove as a publisher. This directory will no longer send messages to the specified Amazon
    SNS topic."""

    topic_name: str = Field(alias="TopicName")
    """The name of the Amazon SNS topic from which to remove the directory as a publisher."""


class DeregisterEventTopicRequestDict(TypedDict):
    directory_id: str
    topic_name: str
