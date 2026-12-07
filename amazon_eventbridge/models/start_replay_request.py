from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .replay_destination import ReplayDestination, ReplayDestinationDict


class StartReplayRequest(SdkBaseModel):
    replay_name: str = Field(alias="ReplayName")
    """The name of the replay to start."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the replay to start."""

    event_source_arn: str = Field(alias="EventSourceArn")
    """The ARN of the archive to replay events from."""

    event_start_time: RFC3339DateTime = Field(alias="EventStartTime")
    """A time stamp for the time to start replaying events. Only events that occurred between the EventStartTime and
    EventEndTime are replayed."""

    event_end_time: RFC3339DateTime = Field(alias="EventEndTime")
    """A time stamp for the time to stop replaying events. Only events that occurred between the EventStartTime and
    EventEndTime are replayed."""

    destination: ReplayDestination = Field(alias="Destination")


class StartReplayRequestDict(TypedDict):
    replay_name: str
    description: NotRequired[str]
    event_source_arn: str
    event_start_time: RFC3339DateTime
    event_end_time: RFC3339DateTime
    destination: ReplayDestinationDict
