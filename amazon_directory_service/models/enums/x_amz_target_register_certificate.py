from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRegisterCertificate(str, Enum):
    DIRECTORY_SERVICE_20150416_REGISTER_CERTIFICATE = "DirectoryService_20150416.RegisterCertificate"

    __str__ = str.__str__


XAmzTargetRegisterCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetRegisterCertificate | str, open_enum_validator(XAmzTargetRegisterCertificate)
]
