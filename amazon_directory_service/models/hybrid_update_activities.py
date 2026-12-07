from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hybrid_update_info_entry import HybridUpdateInfoEntry, HybridUpdateInfoEntryDict


class HybridUpdateActivities(SdkBaseModel):
    self_managed_instances: Optional[list[HybridUpdateInfoEntry]] = Field(default=UNSET, alias="SelfManagedInstances")
    """A list of update activities related to the self-managed instances with SSM in the self-managed instances with SSM
    hybrid directory configuration."""

    hybrid_administrator_account: Optional[list[HybridUpdateInfoEntry]] = Field(
        default=UNSET, alias="HybridAdministratorAccount"
    )
    """A list of update activities related to hybrid directory administrator account changes."""


class HybridUpdateActivitiesDict(TypedDict):
    self_managed_instances: NotRequired[list[HybridUpdateInfoEntryDict]]
    hybrid_administrator_account: NotRequired[list[HybridUpdateInfoEntryDict]]
