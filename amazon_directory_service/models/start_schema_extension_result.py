from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartSchemaExtensionResult(SdkBaseModel):
    schema_extension_id: Optional[str] = Field(default=UNSET, alias="SchemaExtensionId")
    """The identifier of the schema extension that will be applied."""


class StartSchemaExtensionResultDict(TypedDict):
    schema_extension_id: NotRequired[str]
