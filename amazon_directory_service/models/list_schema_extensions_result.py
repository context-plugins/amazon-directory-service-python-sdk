from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .schema_extension_info import SchemaExtensionInfo, SchemaExtensionInfoDict


class ListSchemaExtensionsResult(SdkBaseModel):
    schema_extensions_info: Optional[list[SchemaExtensionInfo]] = Field(default=UNSET, alias="SchemaExtensionsInfo")
    """Information about the schema extensions applied to the directory."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to
    ListSchemaExtensions to retrieve the next set of items."""


class ListSchemaExtensionsResultDict(TypedDict):
    schema_extensions_info: NotRequired[list[SchemaExtensionInfoDict]]
    next_token: NotRequired[str]
