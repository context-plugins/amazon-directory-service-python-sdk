from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.update_type_aws_directory_service_operations_api import UpdateTypeAwsDirectoryServiceOperationsApiOrStr


class DescribeHybridAdUpdateRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The identifier of the hybrid directory for which to retrieve update information."""

    update_type: Optional[UpdateTypeAwsDirectoryServiceOperationsApiOrStr] = Field(default=UNSET, alias="UpdateType")
    """The type of update activities to retrieve. Valid values include SelfManagedInstances and
    HybridAdministratorAccount."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token from a previous request to DescribeHybridADUpdate. Pass null if this is the first
    request."""


class DescribeHybridAdUpdateRequestDict(TypedDict):
    directory_id: str
    update_type: NotRequired[UpdateTypeAwsDirectoryServiceOperationsApiOrStr]
    next_token: NotRequired[str]
