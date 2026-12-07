from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSchemaExtensionsRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory from which to retrieve the schema extension information."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The ListSchemaExtensions.NextToken value from a previous call to ListSchemaExtensions. Pass null if this is the
    first call."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of items to return."""


class ListSchemaExtensionsRequestDict(TypedDict):
    directory_id: str
    next_token: NotRequired[str]
    limit: NotRequired[int]
