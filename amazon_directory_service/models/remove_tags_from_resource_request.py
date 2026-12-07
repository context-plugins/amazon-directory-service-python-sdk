from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsFromResourceRequest(SdkBaseModel):
    resource_id: str = Field(alias="ResourceId")
    """Identifier (ID) of the directory from which to remove the tag."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag key (name) of the tag to be removed."""


class RemoveTagsFromResourceRequestDict(TypedDict):
    resource_id: str
    tag_keys: list[str]
