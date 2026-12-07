from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_event_bridge_replay_api import StateAmazonEventBridgeReplayApiOrStr
from .replay_destination import ReplayDestination, ReplayDestinationDict


class DescribeReplayResponse(SdkBaseModel):
    replay_name: Optional[str] = Field(default=UNSET, alias="ReplayName")
    """The name of the replay."""

    replay_arn: Optional[str] = Field(default=UNSET, alias="ReplayArn")
    """The ARN of the replay."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the replay."""

    state: Optional[StateAmazonEventBridgeReplayApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the replay."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the replay is in the current state."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the archive events were replayed from."""

    destination: Optional[ReplayDestination] = Field(default=UNSET, alias="Destination")
    event_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventStartTime")
    """The time stamp of the first event that was last replayed from the archive."""

    event_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventEndTime")
    """The time stamp for the last event that was replayed from the archive."""

    event_last_replayed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EventLastReplayedTime")
    """The time that the event was last replayed."""

    replay_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplayStartTime")
    """A time stamp for the time that the replay started."""

    replay_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplayEndTime")
    """A time stamp for the time that the replay stopped."""


class DescribeReplayResponseDict(TypedDict):
    replay_name: NotRequired[str]
    replay_arn: NotRequired[str]
    description: NotRequired[str]
    state: NotRequired[StateAmazonEventBridgeReplayApiOrStr]
    state_reason: NotRequired[str]
    event_source_arn: NotRequired[str]
    destination: NotRequired[ReplayDestinationDict]
    event_start_time: NotRequired[RFC3339DateTime]
    event_end_time: NotRequired[RFC3339DateTime]
    event_last_replayed_time: NotRequired[RFC3339DateTime]
    replay_start_time: NotRequired[RFC3339DateTime]
    replay_end_time: NotRequired[RFC3339DateTime]
