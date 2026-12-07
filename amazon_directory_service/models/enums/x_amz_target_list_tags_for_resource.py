from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTagsForResource(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_TAGS_FOR_RESOURCE = "DirectoryService_20150416.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetListTagsForResourceOrStr: TypeAlias = Annotated[
    XAmzTargetListTagsForResource | str, open_enum_validator(XAmzTargetListTagsForResource)
]
