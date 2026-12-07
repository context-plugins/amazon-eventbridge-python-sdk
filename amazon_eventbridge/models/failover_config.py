from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .primary import Primary, PrimaryDict
from .secondary import Secondary, SecondaryDict


class FailoverConfig(SdkBaseModel):
    primary: Primary = Field(alias="Primary")
    secondary: Secondary = Field(alias="Secondary")


class FailoverConfigDict(TypedDict):
    primary: PrimaryDict
    secondary: SecondaryDict
