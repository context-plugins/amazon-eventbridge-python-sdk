from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemoveTargetsRequest(SdkBaseModel):
    rule: str = Field(alias="Rule")
    """The name of the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used."""

    ids: list[str] = Field(alias="Ids")
    """The IDs of the targets to remove from the rule."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify Force as
    True to remove targets. This parameter is ignored for rules that are not managed rules. You can check whether a rule
    is a managed rule by using DescribeRule or ListRules and checking the ManagedBy field of the response."""


class RemoveTargetsRequestDict(TypedDict):
    rule: str
    event_bus_name: NotRequired[str]
    ids: list[str]
    force: NotRequired[bool]
