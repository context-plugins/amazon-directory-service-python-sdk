from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateAliasResult(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory."""

    alias: Optional[str] = Field(default=UNSET, alias="Alias")
    """The alias for the directory."""


class CreateAliasResultDict(TypedDict):
    directory_id: NotRequired[str]
    alias: NotRequired[str]
