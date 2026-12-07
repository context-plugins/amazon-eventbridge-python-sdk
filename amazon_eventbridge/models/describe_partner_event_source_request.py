from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribePartnerEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the event source to display."""


class DescribePartnerEventSourceRequestDict(TypedDict):
    name: str
