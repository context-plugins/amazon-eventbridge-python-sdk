from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state import StateOrStr


class Archive(SdkBaseModel):
    archive_name: Optional[str] = Field(default=UNSET, alias="ArchiveName")
    """The name of the archive."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the event bus associated with the archive. Only events from this event bus are sent to the archive."""

    state: Optional[StateOrStr] = Field(default=UNSET, alias="State")
    """The current state of the archive."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """A description for the reason that the archive is in the current state."""

    retention_days: Optional[int] = Field(default=UNSET, alias="RetentionDays")
    """The number of days to retain events in the archive before they are deleted."""

    size_bytes: Optional[int] = Field(default=UNSET, alias="SizeBytes")
    """The size of the archive, in bytes."""

    event_count: Optional[int] = Field(default=UNSET, alias="EventCount")
    """The number of events in the archive."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time stamp for the time that the archive was created."""


class ArchiveDict(TypedDict):
    archive_name: NotRequired[str]
    event_source_arn: NotRequired[str]
    state: NotRequired[StateOrStr]
    state_reason: NotRequired[str]
    retention_days: NotRequired[int]
    size_bytes: NotRequired[int]
    event_count: NotRequired[int]
    creation_time: NotRequired[RFC3339DateTime]
