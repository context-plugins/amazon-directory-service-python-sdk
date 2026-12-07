from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeSharedDirectoriesRequest(SdkBaseModel):
    owner_directory_id: str = Field(alias="OwnerDirectoryId")
    """Returns the identifier of the directory in the directory owner account."""

    shared_directory_ids: Optional[list[str]] = Field(default=UNSET, alias="SharedDirectoryIds")
    """A list of identifiers of all shared directories in your account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The DescribeSharedDirectoriesResult.NextToken value from a previous call to DescribeSharedDirectories. Pass null
    if this is the first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The number of shared directories to return in the response object."""


class DescribeSharedDirectoriesRequestDict(TypedDict):
    owner_directory_id: str
    shared_directory_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    limit: NotRequired[int]
