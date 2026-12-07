from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventBusRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the event bus to delete."""


class DeleteEventBusRequestDict(TypedDict):
    name: str
