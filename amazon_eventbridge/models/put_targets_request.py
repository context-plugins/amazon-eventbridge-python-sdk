from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target import Target, TargetDict


class PutTargetsRequest(SdkBaseModel):
    rule: str = Field(alias="Rule")
    """The name of the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used."""

    targets: list[Target] = Field(alias="Targets")
    """The targets to update or add to the rule."""


class PutTargetsRequestDict(TypedDict):
    rule: str
    event_bus_name: NotRequired[str]
    targets: list[TargetDict]
