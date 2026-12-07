from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSchemaExtensions(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_SCHEMA_EXTENSIONS = "DirectoryService_20150416.ListSchemaExtensions"

    __str__ = str.__str__


XAmzTargetListSchemaExtensionsOrStr: TypeAlias = Annotated[
    XAmzTargetListSchemaExtensions | str, open_enum_validator(XAmzTargetListSchemaExtensions)
]
