from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAliasRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which to create the alias."""

    alias: str = Field(alias="Alias")
    """The requested alias. The alias must be unique amongst all aliases in Amazon Web Services. This operation throws
    an EntityAlreadyExistsException error if the alias already exists."""


class CreateAliasRequestDict(TypedDict):
    directory_id: str
    alias: str
