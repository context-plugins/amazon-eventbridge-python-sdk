from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .put_events_result_entry import PutEventsResultEntry, PutEventsResultEntryDict


class PutEventsResponse(SdkBaseModel):
    failed_entry_count: Optional[int] = Field(default=UNSET, alias="FailedEntryCount")
    """The number of failed entries."""

    entries: Optional[list[PutEventsResultEntry]] = Field(default=UNSET, alias="Entries")
    """The successfully and unsuccessfully ingested events results. If the ingestion was successful, the entry has the
    event ID in it. Otherwise, you can use the error code and error message to identify the problem with the entry. For
    each record, the index of the response element is the same as the index in the request array."""


class PutEventsResponseDict(TypedDict):
    failed_entry_count: NotRequired[int]
    entries: NotRequired[list[PutEventsResultEntryDict]]
