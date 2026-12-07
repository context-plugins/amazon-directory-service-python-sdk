from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDirectoryDataAccessRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The directory identifier."""


class DescribeDirectoryDataAccessRequestDict(TypedDict):
    directory_id: str
