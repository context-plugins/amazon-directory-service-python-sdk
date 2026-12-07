from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The function that the registered certificate performs. Valid values include ClientLDAPS or ClientCertAuth. The
    default value is ClientLDAPS."""

    CLIENT_CERT_AUTH = "ClientCertAuth"
    CLIENT_LDAPS = "ClientLDAPS"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
