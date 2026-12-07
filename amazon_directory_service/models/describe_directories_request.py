from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeDirectoriesRequest(SdkBaseModel):
    directory_ids: Optional[list[str]] = Field(default=UNSET, alias="DirectoryIds")
    """A list of identifiers of the directories for which to obtain the information. If this member is null, all
    directories that belong to the current account are returned. An empty list results in an InvalidParameterException
    being thrown."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeDirectoriesResult.NextToken value from a previous call to DescribeDirectories. Pass null if this is
    the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to return. If this value is zero, the maximum number of items is specified by the
    limitations of the operation."""


class DescribeDirectoriesRequestDict(TypedDict):
    directory_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
