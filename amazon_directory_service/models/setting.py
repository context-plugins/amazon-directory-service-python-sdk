from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Setting(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the directory setting. For example: TLS_1_0"""

    value: str = Field(alias="Value")
    """The value of the directory setting for which to retrieve information. For example, for TLS_1_0, the valid values
    are: Enable and Disable."""


class SettingDict(TypedDict):
    name: str
    value: str
