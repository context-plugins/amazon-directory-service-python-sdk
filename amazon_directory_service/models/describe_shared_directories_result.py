from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .shared_directory import SharedDirectory, SharedDirectoryDict


class DescribeSharedDirectoriesResult(SdkBaseModel):
    shared_directories: Optional[list[SharedDirectory]] = Field(default=UNSET, alias="SharedDirectories")
    """A list of all shared directories in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, token that indicates that more results are available. Pass this value for the NextToken parameter in
    a subsequent call to DescribeSharedDirectories to retrieve the next set of items."""


class DescribeSharedDirectoriesResultDict(TypedDict):
    shared_directories: NotRequired[list[SharedDirectoryDict]]
    next_token: NotRequired[str]
