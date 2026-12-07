from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveRegionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which you want to remove Region replication."""


class RemoveRegionRequestDict(TypedDict):
    directory_id: str
