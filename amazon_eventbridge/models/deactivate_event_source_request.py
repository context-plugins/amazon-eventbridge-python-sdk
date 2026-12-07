from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeactivateEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the partner event source to deactivate."""


class DeactivateEventSourceRequestDict(TypedDict):
    name: str
