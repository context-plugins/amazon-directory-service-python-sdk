from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddTagsToResource(str, Enum):
    DIRECTORY_SERVICE_20150416_ADD_TAGS_TO_RESOURCE = "DirectoryService_20150416.AddTagsToResource"

    __str__ = str.__str__


XAmzTargetAddTagsToResourceOrStr: TypeAlias = Annotated[
    XAmzTargetAddTagsToResource | str, open_enum_validator(XAmzTargetAddTagsToResource)
]
