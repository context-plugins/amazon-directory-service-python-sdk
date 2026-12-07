from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .conditional_forwarder import ConditionalForwarder, ConditionalForwarderDict


class DescribeConditionalForwardersResult(SdkBaseModel):
    conditional_forwarders: Optional[list[ConditionalForwarder]] = Field(default=UNSET, alias="ConditionalForwarders")
    """The list of conditional forwarders that have been created."""


class DescribeConditionalForwardersResultDict(TypedDict):
    conditional_forwarders: NotRequired[list[ConditionalForwarderDict]]
