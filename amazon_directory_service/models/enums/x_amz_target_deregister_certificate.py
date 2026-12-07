from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeregisterCertificate(str, Enum):
    DIRECTORY_SERVICE_20150416_DEREGISTER_CERTIFICATE = "DirectoryService_20150416.DeregisterCertificate"

    __str__ = str.__str__


XAmzTargetDeregisterCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDeregisterCertificate | str, open_enum_validator(XAmzTargetDeregisterCertificate)
]
