from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.replication_scope import ReplicationScopeOrStr


class ConditionalForwarder(SdkBaseModel):
    remote_domain_name: Optional[str] = Field(default=UNSET, alias="RemoteDomainName")
    """The fully qualified domain name (FQDN) of the remote domains pointed to by the conditional forwarder."""

    dns_ip_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpAddrs")
    """The IP addresses of the remote DNS server associated with RemoteDomainName. This is the IP address of the DNS
    server that your conditional forwarder points to."""

    dns_ipv6_addrs: Optional[list[str]] = Field(default=UNSET, alias="DnsIpv6Addrs")
    """The IPv6 addresses of the remote DNS server associated with RemoteDomainName. This is the IPv6 address of the DNS
    server that your conditional forwarder points to."""

    replication_scope: Optional[ReplicationScopeOrStr] = Field(default=UNSET, alias="ReplicationScope")
    """The replication scope of the conditional forwarder. The only allowed value is Domain, which will replicate the
    conditional forwarder to all of the domain controllers for your Amazon Web Services directory."""


class ConditionalForwarderDict(TypedDict):
    remote_domain_name: NotRequired[str]
    dns_ip_addrs: NotRequired[list[str]]
    dns_ipv6_addrs: NotRequired[list[str]]
    replication_scope: NotRequired[ReplicationScopeOrStr]
