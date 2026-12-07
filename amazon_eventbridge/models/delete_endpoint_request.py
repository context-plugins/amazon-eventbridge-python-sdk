from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEndpointRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the endpoint you want to delete. For example, "Name":"us-east-2-custom_bus_A-endpoint".."""


class DeleteEndpointRequestDict(TypedDict):
    name: str
