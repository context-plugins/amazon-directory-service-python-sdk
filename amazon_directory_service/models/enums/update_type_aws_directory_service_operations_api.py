from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateTypeAwsDirectoryServiceOperationsApi(str, Enum):
    """The type of update activities to retrieve. Valid values include SelfManagedInstances and
    HybridAdministratorAccount."""

    SELF_MANAGED_INSTANCES = "SelfManagedInstances"
    HYBRID_ADMINISTRATOR_ACCOUNT = "HybridAdministratorAccount"

    __str__ = str.__str__


UpdateTypeAwsDirectoryServiceOperationsApiOrStr: TypeAlias = Annotated[
    UpdateTypeAwsDirectoryServiceOperationsApi | str, open_enum_validator(UpdateTypeAwsDirectoryServiceOperationsApi)
]
