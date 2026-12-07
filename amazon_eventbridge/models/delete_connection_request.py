from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteConnectionRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the connection to delete."""


class DeleteConnectionRequestDict(TypedDict):
    name: str
