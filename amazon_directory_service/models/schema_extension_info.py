from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.schema_extension_status import SchemaExtensionStatusOrStr


class SchemaExtensionInfo(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The identifier of the directory to which the schema extension is applied."""

    schema_extension_id: Optional[str] = Field(default=UNSET, alias="SchemaExtensionId")
    """The identifier of the schema extension."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the schema extension."""

    schema_extension_status: Optional[SchemaExtensionStatusOrStr] = Field(default=UNSET, alias="SchemaExtensionStatus")
    """The current status of the schema extension."""

    schema_extension_status_reason: Optional[str] = Field(default=UNSET, alias="SchemaExtensionStatusReason")
    """The reason for the SchemaExtensionStatus."""

    start_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDateTime")
    """The date and time that the schema extension started being applied to the directory."""

    end_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDateTime")
    """The date and time that the schema extension was completed."""


class SchemaExtensionInfoDict(TypedDict):
    directory_id: NotRequired[str]
    schema_extension_id: NotRequired[str]
    description: NotRequired[str]
    schema_extension_status: NotRequired[SchemaExtensionStatusOrStr]
    schema_extension_status_reason: NotRequired[str]
    start_date_time: NotRequired[RFC3339DateTime]
    end_date_time: NotRequired[RFC3339DateTime]
