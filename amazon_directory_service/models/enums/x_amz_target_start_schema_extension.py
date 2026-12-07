from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartSchemaExtension(str, Enum):
    DIRECTORY_SERVICE_20150416_START_SCHEMA_EXTENSION = "DirectoryService_20150416.StartSchemaExtension"

    __str__ = str.__str__


XAmzTargetStartSchemaExtensionOrStr: TypeAlias = Annotated[
    XAmzTargetStartSchemaExtension | str, open_enum_validator(XAmzTargetStartSchemaExtension)
]
