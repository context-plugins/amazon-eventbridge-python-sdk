from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_omkasg import StateVariantOmkasgOrStr
from .tag_model import TagModel, TagModelDict


class PutRuleRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rule that you are creating or updating."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="ScheduleExpression")
    """The scheduling expression. For example, "cron(0 20 * * ? *)" or "rate(5 minutes)"."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The event pattern. For more information, see Amazon EventBridge event patterns in the Amazon EventBridge User
    Guide ."""

    state: Optional[StateVariantOmkasgOrStr] = Field(default=UNSET, alias="State")
    """The state of the rule. Valid values include: DISABLED: The rule is disabled. EventBridge does not match any
    events against the rule. ENABLED: The rule is enabled. EventBridge matches events against the rule, except for
    Amazon Web Services management events delivered through CloudTrail. ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS:
    The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.
    Management events provide visibility into management operations that are performed on resources in your Amazon Web
    Services account. These are also know"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the rule."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the rule. If you're setting an event bus in
    another account as the target and that account granted permission to your account through an organization instead of
    directly by the account ID, you must specify a RoleArn with proper permissions in the Target structure, instead of
    here in this parameter."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The list of key-value pairs to associate with the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus to associate with this rule. If you omit this, the default event bus is used."""


class PutRuleRequestDict(TypedDict):
    name: str
    schedule_expression: NotRequired[str]
    event_pattern: NotRequired[str]
    state: NotRequired[StateVariantOmkasgOrStr]
    description: NotRequired[str]
    role_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    event_bus_name: NotRequired[str]
