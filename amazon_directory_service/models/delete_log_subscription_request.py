from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteLogSubscriptionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """Identifier of the directory whose log subscription you want to delete."""


class DeleteLogSubscriptionRequestDict(TypedDict):
    directory_id: str
