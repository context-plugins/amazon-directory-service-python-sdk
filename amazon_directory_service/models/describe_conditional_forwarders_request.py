from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeConditionalForwardersRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The directory ID for which to get the list of associated conditional forwarders."""

    remote_domain_names: Optional[list[str]] = Field(default=UNSET, alias="RemoteDomainNames")
    """The fully qualified domain names (FQDN) of the remote domains for which to get the list of associated conditional
    forwarders. If this member is null, all conditional forwarders are returned."""


class DescribeConditionalForwardersRequestDict(TypedDict):
    directory_id: str
    remote_domain_names: NotRequired[list[str]]
