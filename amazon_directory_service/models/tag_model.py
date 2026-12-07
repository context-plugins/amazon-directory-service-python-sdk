from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagModel(SdkBaseModel):
    key: str = Field(alias="Key")
    r"""Required name of the tag. The string value can be Unicode characters and cannot be prefixed with "aws:". The
    string can contain only the set of Unicode letters, digits, white-space, '_', '.', '/', '=', '+', '-', ':', '@'(Java
    regex: "^([\\p{L}\\p{Z}\\p{N}_.:/=+\\-]*)$")."""

    value: str = Field(alias="Value")
    r"""The optional value of the tag. The string value can be Unicode characters. The string can contain only the set
    of Unicode letters, digits, white-space, '_', '.', '/', '=', '+', '-', ':', '@' (Java regex:
    "^([\\p{L}\\p{Z}\\p{N}_.:/=+\\-]*)$")."""


class TagModelDict(TypedDict):
    key: str
    value: str
