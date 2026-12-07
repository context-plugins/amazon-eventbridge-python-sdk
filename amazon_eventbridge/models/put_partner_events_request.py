from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_partner_events_request_entry import PutPartnerEventsRequestEntry, PutPartnerEventsRequestEntryDict


class PutPartnerEventsRequest(SdkBaseModel):
    entries: list[PutPartnerEventsRequestEntry] = Field(alias="Entries")
    """The list of events to write to the event bus."""


class PutPartnerEventsRequestDict(TypedDict):
    entries: list[PutPartnerEventsRequestEntryDict]
