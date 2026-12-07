from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisableDirectoryDataAccessRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The directory identifier."""


class DisableDirectoryDataAccessRequestDict(TypedDict):
    directory_id: str
