from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEndpointRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the endpoint you want to get information about. For example,
    "Name":"us-east-2-custom_bus_A-endpoint"."""

    home_region: Optional[str] = Field(default=UNSET, alias="HomeRegion")
    """The primary Region of the endpoint you want to get information about. For example "HomeRegion": "us-east-1"."""


class DescribeEndpointRequestDict(TypedDict):
    name: str
    home_region: NotRequired[str]
