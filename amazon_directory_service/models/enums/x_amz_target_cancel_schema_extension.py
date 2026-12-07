from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCancelSchemaExtension(str, Enum):
    DIRECTORY_SERVICE_20150416_CANCEL_SCHEMA_EXTENSION = "DirectoryService_20150416.CancelSchemaExtension"

    __str__ = str.__str__


XAmzTargetCancelSchemaExtensionOrStr: TypeAlias = Annotated[
    XAmzTargetCancelSchemaExtension | str, open_enum_validator(XAmzTargetCancelSchemaExtension)
]
