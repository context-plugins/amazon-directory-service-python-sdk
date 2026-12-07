from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEventTopicsRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The Directory ID for which to get the list of associated Amazon SNS topics. If this member is null, associations
    for all Directory IDs are returned."""

    topic_names: Optional[list[str]] = Field(default=UNSET, alias="TopicNames")
    """A list of Amazon SNS topic names for which to obtain the information. If this member is null, all associations
    for the specified Directory ID are returned. An empty list results in an InvalidParameterException being thrown."""


class DescribeEventTopicsRequestDict(TypedDict):
    directory_id: NotRequired[str]
    topic_names: NotRequired[list[str]]
