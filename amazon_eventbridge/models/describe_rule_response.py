from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_event_bridge_rules_api import StateAmazonEventBridgeRulesApiOrStr


class DescribeRuleResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the rule."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the rule."""

    event_pattern: Optional[str] = Field(default=UNSET, alias="EventPattern")
    """The event pattern. For more information, see Events and Event Patterns in the Amazon EventBridge User Guide ."""

    schedule_expression: Optional[str] = Field(default=UNSET, alias="ScheduleExpression")
    """The scheduling expression. For example, "cron(0 20 * * ? *)", "rate(5 minutes)"."""

    state: Optional[StateAmazonEventBridgeRulesApiOrStr] = Field(default=UNSET, alias="State")
    """Specifies whether the rule is enabled or disabled."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the rule."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The Amazon Resource Name (ARN) of the IAM role associated with the rule."""

    managed_by: Optional[str] = Field(default=UNSET, alias="ManagedBy")
    """If this is a managed rule, created by an Amazon Web Services service on your behalf, this field displays the
    principal name of the Amazon Web Services service that created the rule."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name of the event bus associated with the rule."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The account ID of the user that created the rule. If you use PutRule to put a rule on an event bus in another
    account, the other account is the owner of the rule, and the rule ARN includes the account ID for that account.
    However, the value for CreatedBy is the account ID as the account that created the rule in the other account."""


class DescribeRuleResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    event_pattern: NotRequired[str]
    schedule_expression: NotRequired[str]
    state: NotRequired[StateAmazonEventBridgeRulesApiOrStr]
    description: NotRequired[str]
    role_arn: NotRequired[str]
    managed_by: NotRequired[str]
    event_bus_name: NotRequired[str]
    created_by: NotRequired[str]
