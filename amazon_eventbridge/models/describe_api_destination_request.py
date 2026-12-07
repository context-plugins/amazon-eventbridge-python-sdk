from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeApiDestinationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the API destination to retrieve."""


class DescribeApiDestinationRequestDict(TypedDict):
    name: str
