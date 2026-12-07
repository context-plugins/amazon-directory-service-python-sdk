from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.authentication_protocol import AuthenticationProtocolOrStr


class RadiusSettings(SdkBaseModel):
    radius_servers: Optional[list[str]] = Field(default=UNSET, alias="RadiusServers")
    """The fully qualified domain name (FQDN) or IP addresses of the RADIUS server endpoints, or the FQDN or IP
    addresses of your RADIUS server load balancer."""

    radius_servers_ipv6: Optional[list[str]] = Field(default=UNSET, alias="RadiusServersIpv6")
    """The IPv6 addresses of the RADIUS server endpoints or RADIUS server load balancer."""

    radius_port: Optional[int] = Field(default=UNSET, alias="RadiusPort")
    """The port that your RADIUS server is using for communications. Your self-managed network must allow inbound
    traffic over this port from the Directory Service servers."""

    radius_timeout: Optional[int] = Field(default=UNSET, alias="RadiusTimeout")
    """The amount of time, in seconds, to wait for the RADIUS server to respond."""

    radius_retries: Optional[int] = Field(default=UNSET, alias="RadiusRetries")
    """The maximum number of times that communication with the RADIUS server is retried after the initial attempt."""

    shared_secret: Optional[str] = Field(default=UNSET, alias="SharedSecret")
    """Required for enabling RADIUS on the directory."""

    authentication_protocol: Optional[AuthenticationProtocolOrStr] = Field(
        default=UNSET, alias="AuthenticationProtocol"
    )
    """The protocol specified for your RADIUS endpoints."""

    display_label: Optional[str] = Field(default=UNSET, alias="DisplayLabel")
    """Not currently used."""

    use_same_username: Optional[bool] = Field(default=UNSET, alias="UseSameUsername")
    """Not currently used."""


class RadiusSettingsDict(TypedDict):
    radius_servers: NotRequired[list[str]]
    radius_servers_ipv6: NotRequired[list[str]]
    radius_port: NotRequired[int]
    radius_timeout: NotRequired[int]
    radius_retries: NotRequired[int]
    shared_secret: NotRequired[str]
    authentication_protocol: NotRequired[AuthenticationProtocolOrStr]
    display_label: NotRequired[str]
    use_same_username: NotRequired[bool]
