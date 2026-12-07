from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRuleRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used."""

    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """If this is a managed rule, created by an Amazon Web Services service on your behalf, you must specify Force as
    True to delete the rule. This parameter is ignored for rules that are not managed rules. You can check whether a
    rule is a managed rule by using DescribeRule or ListRules and checking the ManagedBy field of the response."""


class DeleteRuleRequestDict(TypedDict):
    name: str
    event_bus_name: NotRequired[str]
    force: NotRequired[bool]
