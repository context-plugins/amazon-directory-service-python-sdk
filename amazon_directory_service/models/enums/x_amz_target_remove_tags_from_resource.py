from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTagsFromResource(str, Enum):
    DIRECTORY_SERVICE_20150416_REMOVE_TAGS_FROM_RESOURCE = "DirectoryService_20150416.RemoveTagsFromResource"

    __str__ = str.__str__


XAmzTargetRemoveTagsFromResourceOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTagsFromResource | str, open_enum_validator(XAmzTargetRemoveTagsFromResource)
]
