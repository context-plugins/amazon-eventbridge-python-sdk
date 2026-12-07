from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_event_bridge_replay_api import StateAmazonEventBridgeReplayApiOrStr


class CancelReplayResponse(SdkBaseModel):
    replay_arn: Optional[str] = Field(default=UNSET, alias="ReplayArn")
    """The ARN of the replay to cancel."""

    state: Optional[StateAmazonEventBridgeReplayApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the replay."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the replay is in the current state."""


class CancelReplayResponseDict(TypedDict):
    replay_arn: NotRequired[str]
    state: NotRequired[StateAmazonEventBridgeReplayApiOrStr]
    state_reason: NotRequired[str]
