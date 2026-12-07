from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.selective_auth_trust import SelectiveAuthTrustOrStr
from .enums.trust_direction_trust import TrustDirectionTrustOrStr
from .enums.trust_state import TrustStateOrStr
from .enums.trust_type import TrustTypeOrStr


class Trust(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The Directory ID of the Amazon Web Services directory involved in the trust relationship."""

    trust_id: Optional[str] = Field(default=UNSET, alias="TrustId")
    """The unique ID of the trust relationship."""

    remote_domain_name: Optional[str] = Field(default=UNSET, alias="RemoteDomainName")
    """The Fully Qualified Domain Name (FQDN) of the external domain involved in the trust relationship."""

    trust_type: Optional[TrustTypeOrStr] = Field(default=UNSET, alias="TrustType")
    """The trust relationship type. Forest is the default."""

    trust_direction: Optional[TrustDirectionTrustOrStr] = Field(default=UNSET, alias="TrustDirection")
    """The trust relationship direction."""

    trust_state: Optional[TrustStateOrStr] = Field(default=UNSET, alias="TrustState")
    """The trust relationship state."""

    created_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDateTime")
    """The date and time that the trust relationship was created."""

    last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedDateTime")
    """The date and time that the trust relationship was last updated."""

    state_last_updated_date_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StateLastUpdatedDateTime")
    """The date and time that the TrustState was last updated."""

    trust_state_reason: Optional[str] = Field(default=UNSET, alias="TrustStateReason")
    """The reason for the TrustState."""

    selective_auth: Optional[SelectiveAuthTrustOrStr] = Field(default=UNSET, alias="SelectiveAuth")
    """Current state of selective authentication for the trust."""


class TrustDict(TypedDict):
    directory_id: NotRequired[str]
    trust_id: NotRequired[str]
    remote_domain_name: NotRequired[str]
    trust_type: NotRequired[TrustTypeOrStr]
    trust_direction: NotRequired[TrustDirectionTrustOrStr]
    trust_state: NotRequired[TrustStateOrStr]
    created_date_time: NotRequired[RFC3339DateTime]
    last_updated_date_time: NotRequired[RFC3339DateTime]
    state_last_updated_date_time: NotRequired[RFC3339DateTime]
    trust_state_reason: NotRequired[str]
    selective_auth: NotRequired[SelectiveAuthTrustOrStr]
