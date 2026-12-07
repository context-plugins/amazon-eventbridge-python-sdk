from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutPartnerEventsResultEntry(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The ID of the event."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code that indicates why the event submission failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message that explains why the event submission failed."""


class PutPartnerEventsResultEntryDict(TypedDict):
    event_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
