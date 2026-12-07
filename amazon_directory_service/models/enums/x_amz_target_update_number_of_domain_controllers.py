from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateNumberOfDomainControllers(str, Enum):
    DIRECTORY_SERVICE_20150416_UPDATE_NUMBER_OF_DOMAIN_CONTROLLERS = "DirectoryService_20150416.UpdateNumberOfDomainControllers"

    __str__ = str.__str__


XAmzTargetUpdateNumberOfDomainControllersOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateNumberOfDomainControllers | str, open_enum_validator(XAmzTargetUpdateNumberOfDomainControllers)
]
