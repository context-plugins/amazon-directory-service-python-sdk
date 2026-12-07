from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCertificate(str, Enum):
    DIRECTORY_SERVICE_20150416_DESCRIBE_CERTIFICATE = "DirectoryService_20150416.DescribeCertificate"

    __str__ = str.__str__


XAmzTargetDescribeCertificateOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCertificate | str, open_enum_validator(XAmzTargetDescribeCertificate)
]
