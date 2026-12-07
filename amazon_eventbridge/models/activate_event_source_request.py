from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActivateEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the partner event source to activate."""


class ActivateEventSourceRequestDict(TypedDict):
    name: str
