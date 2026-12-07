from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_event_bridge_replay_api import StateAmazonEventBridgeReplayApiOrStr


class Replay(SdkBaseModel):
    replay_name: Optional[str] = Field(default=UNSET, alias="ReplayName")
    """The name of the replay."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the archive to replay event from."""

    state: Optional[StateAmazonEventBridgeReplayApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the replay."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """A description of why the replay is in the current state."""

    event_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventStartTime")
    """A time stamp for the time to start replaying events. This is determined by the time in the event as described in
    Time."""

    event_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventEndTime")
    """A time stamp for the time to start replaying events. Any event with a creation time prior to the EventEndTime
    specified is replayed."""

    event_last_replayed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventLastReplayedTime")
    """A time stamp for the time that the last event was replayed."""

    replay_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplayStartTime")
    """A time stamp for the time that the replay started."""

    replay_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplayEndTime")
    """A time stamp for the time that the replay completed."""


class ReplayDict(TypedDict):
    replay_name: NotRequired[str]
    event_source_arn: NotRequired[str]
    state: NotRequired[StateAmazonEventBridgeReplayApiOrStr]
    state_reason: NotRequired[str]
    event_start_time: NotRequired[RFC3339DateTime]
    event_end_time: NotRequired[RFC3339DateTime]
    event_last_replayed_time: NotRequired[RFC3339DateTime]
    replay_start_time: NotRequired[RFC3339DateTime]
    replay_end_time: NotRequired[RFC3339DateTime]
