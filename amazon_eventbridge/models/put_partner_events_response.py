from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .put_partner_events_result_entry import PutPartnerEventsResultEntry, PutPartnerEventsResultEntryDict


class PutPartnerEventsResponse(SdkBaseModel):
    failed_entry_count: Optional[int] = Field(default=UNSET, alias="FailedEntryCount")
    """The number of events from this operation that could not be written to the partner event bus."""

    entries: Optional[list[PutPartnerEventsResultEntry]] = Field(default=UNSET, alias="Entries")
    """The results for each event entry the partner submitted in this request. If the event was successfully submitted,
    the entry has the event ID in it. Otherwise, you can use the error code and error message to identify the problem
    with the entry. For each record, the index of the response element is the same as the index in the request array."""


class PutPartnerEventsResponseDict(TypedDict):
    failed_entry_count: NotRequired[int]
    entries: NotRequired[list[PutPartnerEventsResultEntryDict]]
