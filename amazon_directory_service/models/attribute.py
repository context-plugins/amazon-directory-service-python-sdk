from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Attribute(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the attribute."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute."""


class AttributeDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
