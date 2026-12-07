from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReplicationScope(str, Enum):
    """The replication scope of the conditional forwarder. The only allowed value is Domain, which will replicate the
    conditional forwarder to all of the domain controllers for your Amazon Web Services directory."""

    DOMAIN = "Domain"

    __str__ = str.__str__


ReplicationScopeOrStr: TypeAlias = Annotated[ReplicationScope | str, open_enum_validator(ReplicationScope)]
