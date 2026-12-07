from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryLimits(SdkBaseModel):
    cloud_only_directories_limit: Optional[int] = Field(default=UNSET, alias="CloudOnlyDirectoriesLimit")
    """The maximum number of cloud directories allowed in the Region."""

    cloud_only_directories_current_count: Optional[int] = Field(default=UNSET, alias="CloudOnlyDirectoriesCurrentCount")
    """The current number of cloud directories in the Region."""

    cloud_only_directories_limit_reached: Optional[bool] = Field(
        default=UNSET, alias="CloudOnlyDirectoriesLimitReached"
    )
    """Indicates if the cloud directory limit has been reached."""

    cloud_only_microsoft_ad_limit: Optional[int] = Field(default=UNSET, alias="CloudOnlyMicrosoftADLimit")
    """The maximum number of Managed Microsoft AD directories allowed in the region."""

    cloud_only_microsoft_ad_current_count: Optional[int] = Field(
        default=UNSET, alias="CloudOnlyMicrosoftADCurrentCount"
    )
    """The current number of Managed Microsoft AD directories in the region."""

    cloud_only_microsoft_ad_limit_reached: Optional[bool] = Field(
        default=UNSET, alias="CloudOnlyMicrosoftADLimitReached"
    )
    """Indicates if the Managed Microsoft AD directory limit has been reached."""

    connected_directories_limit: Optional[int] = Field(default=UNSET, alias="ConnectedDirectoriesLimit")
    """The maximum number of connected directories allowed in the Region."""

    connected_directories_current_count: Optional[int] = Field(default=UNSET, alias="ConnectedDirectoriesCurrentCount")
    """The current number of connected directories in the Region."""

    connected_directories_limit_reached: Optional[bool] = Field(default=UNSET, alias="ConnectedDirectoriesLimitReached")
    """Indicates if the connected directory limit has been reached."""


class DirectoryLimitsDict(TypedDict):
    cloud_only_directories_limit: NotRequired[int]
    cloud_only_directories_current_count: NotRequired[int]
    cloud_only_directories_limit_reached: NotRequired[bool]
    cloud_only_microsoft_ad_limit: NotRequired[int]
    cloud_only_microsoft_ad_current_count: NotRequired[int]
    cloud_only_microsoft_ad_limit_reached: NotRequired[bool]
    connected_directories_limit: NotRequired[int]
    connected_directories_current_count: NotRequired[int]
    connected_directories_limit_reached: NotRequired[bool]
