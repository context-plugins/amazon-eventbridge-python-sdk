from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition import Condition, ConditionDict


class PutPermissionRequest(SdkBaseModel):
    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name of the event bus associated with the rule. If you omit this, the default event bus is used."""

    action: Optional[str] = Field(default=UNSET, alias="Action")
    """The action that you are enabling the other account to perform."""

    principal: Optional[str] = Field(default=UNSET, alias="Principal")
    """The 12-digit Amazon Web Services account ID that you are permitting to put events to your default event bus.
    Specify "*" to permit any account to put events to your default event bus. If you specify "*" without specifying
    Condition, avoid creating rules that may match undesirable events. To create more secure rules, make sure that the
    event pattern for each rule contains an account field with a specific account ID from which to receive events. Rules
    with an account field do not match any events sent from other accounts."""

    statement_id: Optional[str] = Field(default=UNSET, alias="StatementId")
    """An identifier string for the external account that you are granting permissions to. If you later want to revoke
    the permission for this external account, specify this StatementId when you run RemovePermission. Each StatementId
    must be unique."""

    condition: Optional[Condition] = Field(default=UNSET, alias="Condition")
    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """A JSON string that describes the permission policy statement. You can include a Policy parameter in the request
    instead of using the StatementId, Action, Principal, or Condition parameters."""


class PutPermissionRequestDict(TypedDict):
    event_bus_name: NotRequired[str]
    action: NotRequired[str]
    principal: NotRequired[str]
    statement_id: NotRequired[str]
    condition: NotRequired[ConditionDict]
    policy: NotRequired[str]
