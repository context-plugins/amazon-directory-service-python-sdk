from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.group_scope import GroupScopeOrStr
from .enums.group_type import GroupTypeOrStr
from .enums.update_type_aws_directory_service_groups_api import UpdateTypeAwsDirectoryServiceGroupsApiOrStr


class GroupsUpdateGroupRequest(SdkBaseModel):
    sam_account_name: str = Field(alias="SAMAccountName")
    """The name of the group."""

    group_type: Optional[GroupTypeOrStr] = Field(default=UNSET, alias="GroupType")
    """The AD group type. For details, see Active Directory security group type."""

    group_scope: Optional[GroupScopeOrStr] = Field(default=UNSET, alias="GroupScope")
    """The scope of the AD group. For details, see Active Directory security groups."""

    other_attributes: Optional[dict[str, AttributeValue]] = Field(default=UNSET, alias="OtherAttributes")
    """An expression that defines one or more attributes with the data type and the value of each attribute."""

    update_type: Optional[UpdateTypeAwsDirectoryServiceGroupsApiOrStr] = Field(default=UNSET, alias="UpdateType")
    """The type of update to be performed. If no value exists for the attribute, use ADD. Otherwise, use REPLACE to
    change an attribute value or REMOVE to clear the attribute value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique and case-sensitive identifier that you provide to make sure the idempotency of the request, so multiple
    identical calls have the same effect as one single call. A client token is valid for 8 hours after the first request
    that uses it completes. After 8 hours, any request with the same client token is treated as a new request. If the
    request succeeds, any future uses of that token will be idempotent for another 8 hours. If you submit a request with
    the same client token but change one of the other parameters within the 8-hour idempotency window, Directory Service
    Data returns an Confli"""


class GroupsUpdateGroupRequestDict(TypedDict):
    sam_account_name: str
    group_type: NotRequired[GroupTypeOrStr]
    group_scope: NotRequired[GroupScopeOrStr]
    other_attributes: NotRequired[dict[str, AttributeValueDict]]
    update_type: NotRequired[UpdateTypeAwsDirectoryServiceGroupsApiOrStr]
    client_token: NotRequired[str]
