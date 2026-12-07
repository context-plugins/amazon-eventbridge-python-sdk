from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_event_bridge_operations_api import StateAmazonEventBridgeOperationsApiOrStr


class EventSource(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the event source."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The name of the partner that created the event source."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The date and time the event source was created."""

    expiration_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationTime")
    """The date and time that the event source will expire, if the Amazon Web Services account doesn't create a matching
    event bus for it."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event source."""

    state: Optional[StateAmazonEventBridgeOperationsApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the event source. If it is ACTIVE, you have already created a matching event bus for this event
    source, and that event bus is active. If it is PENDING, either you haven't yet created a matching event bus, or that
    event bus is deactivated. If it is DELETED, you have created a matching event bus, but the event source has since
    been deleted."""


class EventSourceDict(TypedDict):
    arn: NotRequired[str]
    created_by: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    expiration_time: NotRequired[RFC3339DateTime]
    name: NotRequired[str]
    state: NotRequired[StateAmazonEventBridgeOperationsApiOrStr]
