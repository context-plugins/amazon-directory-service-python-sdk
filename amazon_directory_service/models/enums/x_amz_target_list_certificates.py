from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCertificates(str, Enum):
    DIRECTORY_SERVICE_20150416_LIST_CERTIFICATES = "DirectoryService_20150416.ListCertificates"

    __str__ = str.__str__


XAmzTargetListCertificatesOrStr: TypeAlias = Annotated[
    XAmzTargetListCertificates | str, open_enum_validator(XAmzTargetListCertificates)
]
