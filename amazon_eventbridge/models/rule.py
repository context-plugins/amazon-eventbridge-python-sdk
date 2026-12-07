from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_omkasg import StateVariantOmkasgOrStr


class Rule(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the rule."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the rule."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The event pattern of the rule. For more information, see Events and Event Patterns in the Amazon EventBridge User
    Guide ."""

    state: Optional[StateVariantOmkasgOrStr] = Field(default=UNSET, alias="State")
    """The state of the rule. Valid values include: DISABLED: The rule is disabled. EventBridge does not match any
    events against the rule. ENABLED: The rule is enabled. EventBridge matches events against the rule, except for
    Amazon Web Services management events delivered through CloudTrail. ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS:
    The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.
    Management events provide visibility into management operations that are performed on resources in your Amazon Web
    Services account. These are also know"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the rule."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="ScheduleExpression")
    """The scheduling expression. For example, "cron(0 20 * * ? *)", "rate(5 minutes)". For more information, see
    Creating an Amazon EventBridge rule that runs on a schedule."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the role that is used for target invocation. If you're setting an event bus in
    another account as the target and that account granted permission to your account through an organization instead of
    directly by the account ID, you must specify a RoleArn with proper permissions in the Target structure, instead of
    here in this parameter."""

    managed_by: Optional[str] = Field(default=UNSET, alias="ManagedBy")
    """If the rule was created on behalf of your account by an Amazon Web Services service, this field displays the
    principal name of the service that created the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used."""


class RuleDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    event_pattern: NotRequired[str]
    state: NotRequired[StateVariantOmkasgOrStr]
    description: NotRequired[str]
    schedule_expression: NotRequired[str]
    role_arn: NotRequired[str]
    managed_by: NotRequired[str]
    event_bus_name: NotRequired[str]
