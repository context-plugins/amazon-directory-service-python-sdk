from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelSchemaExtensionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory whose schema extension will be canceled."""

    schema_extension_id: str = Field(alias="SchemaExtensionId")
    """The identifier of the schema extension that will be canceled."""


class CancelSchemaExtensionRequestDict(TypedDict):
    directory_id: str
    schema_extension_id: str
