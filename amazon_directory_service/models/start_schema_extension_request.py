from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartSchemaExtensionRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the directory for which the schema extension will be applied to."""

    create_snapshot_before_schema_extension: bool = Field(alias="CreateSnapshotBeforeSchemaExtension")
    """If true, creates a snapshot of the directory before applying the schema extension."""

    ldif_content: str = Field(alias="LdifContent")
    r"""The LDIF file represented as a string. To construct the LdifContent string, precede each line as it would be
    formatted in an ldif file with \n. See the example request below for more details. The file size can be no larger
    than 1MB."""

    description: str = Field(alias="Description")
    """A description of the schema extension."""


class StartSchemaExtensionRequestDict(TypedDict):
    directory_id: str
    create_snapshot_before_schema_extension: bool
    ldif_content: str
    description: str
