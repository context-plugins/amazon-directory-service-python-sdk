from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .directory_description import DirectoryDescription, DirectoryDescriptionDict


class DescribeDirectoriesResult(SdkBaseModel):
    directory_descriptions: Optional[list[DirectoryDescription]] = Field(default=UNSET, alias="DirectoryDescriptions")
    """The list of available DirectoryDescription objects that were retrieved. It is possible that this list contains
    less than the number of items specified in the Limit member of the request. This occurs if there are less than the
    requested number of items left to retrieve, or if the limitations of the operation have been exceeded."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    DescribeDirectories to retrieve the next set of items."""


class DescribeDirectoriesResultDict(TypedDict):
    directory_descriptions: NotRequired[list[DirectoryDescriptionDict]]
    next_token: NotRequired[str]
