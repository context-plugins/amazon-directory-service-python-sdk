from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToResourceRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """Identifier (ID) for the directory to which to add the tag."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to be assigned to the directory."""


class AddTagsToResourceRequestDict(TypedDict):
    resource_id: str
    tags: list[TagModelDict]
