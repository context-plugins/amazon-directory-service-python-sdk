from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateHybridAdResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The unique identifier of the newly created hybrid directory."""


class CreateHybridAdResultDict(TypedDict):
    directory_id: NotRequired[str]
