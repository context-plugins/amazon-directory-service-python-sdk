from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValue(SdkBaseModel):
    """Exactly one member is set."""

    s: Optional[str] = Field(default=UNSET, alias="S")
    """Indicates that the attribute type value is a string. For example: "S": "S Group"
    """

    n: Optional[int] = Field(default=UNSET, alias="N")
    """Indicates that the attribute type value is a number. For example: "N": "16"
    """

    bool_: Optional[bool] = Field(default=UNSET, alias="BOOL")
    """Indicates that the attribute type value is a boolean. For example: "BOOL": true"""

    ss: Optional[list[str]] = Field(default=UNSET, alias="SS")
    """Indicates that the attribute type value is a string set. For example: "SS":
    ["sample_service_class/host.sample.com:1234/sample_service_name_1",
    "sample_service_class/host.sample.com:1234/sample_service_name_2"]"""


class AttributeValueDict(TypedDict):
    s: NotRequired[str]
    n: NotRequired[int]
    bool_: NotRequired[bool]
    ss: NotRequired[list[str]]
