from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeEventSourceRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the partner event source to display the details of."""


class DescribeEventSourceRequestDict(TypedDict):
    name: str
