from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selective_auth import SelectiveAuthOrStr
from .enums.trust_direction import TrustDirectionOrStr
from .enums.trust_type import TrustTypeOrStr


class CreateTrustRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The Directory ID of the Managed Microsoft AD directory for which to establish the trust relationship."""

    remote_domain_name: str = Field(alias="RemoteDomainName")
    """The Fully Qualified Domain Name (FQDN) of the external domain for which to create the trust relationship."""

    trust_password: str = Field(alias="TrustPassword")
    """The trust password. The trust password must be the same password that was used when creating the trust
    relationship on the external domain."""

    trust_direction: TrustDirectionOrStr = Field(alias="TrustDirection")
    """The direction of the trust relationship."""

    trust_type: Optional[TrustTypeOrStr] = Field(default=UNSET, alias="TrustType")
    """The trust relationship type. Forest is the default."""

    conditional_forwarder_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="ConditionalForwarderIpAddrs")
    """The IP addresses of the remote DNS server associated with RemoteDomainName."""

    conditional_forwarder_ipv6_addrs: Optional[list[str]] = Field(default=UNSET, alias="ConditionalForwarderIpv6Addrs")
    """The IPv6 addresses of the remote DNS server associated with RemoteDomainName."""

    selective_auth: Optional[SelectiveAuthOrStr] = Field(default=UNSET, alias="SelectiveAuth")
    """Optional parameter to enable selective authentication for the trust."""


class CreateTrustRequestDict(TypedDict):
    directory_id: str
    remote_domain_name: str
    trust_password: str
    trust_direction: TrustDirectionOrStr
    trust_type: NotRequired[TrustTypeOrStr]
    conditional_forwarder_ip_addrs: NotRequired[list[str]]
    conditional_forwarder_ipv6_addrs: NotRequired[list[str]]
    selective_auth: NotRequired[SelectiveAuthOrStr]
