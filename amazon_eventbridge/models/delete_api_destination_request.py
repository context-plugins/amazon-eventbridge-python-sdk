from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApiDestinationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the destination to delete."""


class DeleteApiDestinationRequestDict(TypedDict):
    name: str
