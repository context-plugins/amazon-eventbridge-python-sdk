from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeRuleRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used."""


class DescribeRuleRequestDict(TypedDict):
    name: str
    event_bus_name: NotRequired[str]
