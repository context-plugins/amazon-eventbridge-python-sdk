from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_event_bridge_endpoint_api import StateAmazonEventBridgeEndpointApiOrStr


class ReplicationConfig(SdkBaseModel):
    state: Optional[StateAmazonEventBridgeEndpointApiOrStr] = Field(default=UNSET, alias="State")
    """The state of event replication."""


class ReplicationConfigDict(TypedDict):
    state: NotRequired[StateAmazonEventBridgeEndpointApiOrStr]
