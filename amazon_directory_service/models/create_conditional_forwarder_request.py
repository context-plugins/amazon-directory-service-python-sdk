from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateConditionalForwarderRequest(SdkBaseModel):
    directory_id: str = Field(alias="DirectoryId")
    """The directory ID of the Amazon Web Services directory for which you are creating the conditional forwarder."""

    remote_domain_name: str = Field(alias="RemoteDomainName")
    """The fully qualified domain name (FQDN) of the remote domain with which you will set up a trust relationship."""

    dns_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddrs")
    """The IP addresses of the remote DNS server associated with RemoteDomainName."""

    dns_ipv6_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpv6Addrs")
    """The IPv6 addresses of the remote DNS server associated with RemoteDomainName."""


class CreateConditionalForwarderRequestDict(TypedDict):
    directory_id: str
    remote_domain_name: str
    dns_ip_addrs: NotRequired[list[str]]
    dns_ipv6_addrs: NotRequired[list[str]]
