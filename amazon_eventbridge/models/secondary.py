from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Secondary(SdkBaseModel):
    route: str = Field(alias="Route")
    """Defines the secondary Region."""


class SecondaryDict(TypedDict):
    route: str
