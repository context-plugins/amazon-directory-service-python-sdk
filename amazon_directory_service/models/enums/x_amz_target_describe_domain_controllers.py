from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeDomainControllers(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_DOMAIN_CONTROLLERS = "DirectoryService_20150416.DescribeDomainControllers"

    __str__ = str.__str__


XAmzTargetDescribeDomainControllersOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeDomainControllers | str, open_enum_validator(XAmzTargetDescribeDomainControllers)
]
