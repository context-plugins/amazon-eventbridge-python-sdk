from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeEventBusRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name or ARN of the event bus to show details for. If you omit this, the default event bus is displayed."""


class DescribeEventBusRequestDict(TypedDict):
    name: NotRequired[str]
