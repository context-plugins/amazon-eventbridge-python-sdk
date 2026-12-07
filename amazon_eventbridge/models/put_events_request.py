from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .put_events_request_entry import PutEventsRequestEntry, PutEventsRequestEntryDict


class PutEventsRequest(SdkBaseModel):
    entries: list[PutEventsRequestEntry] = Field(alias="Entries")
    """The entry that defines an event in your system. You can specify several parameters for the entry such as the
    source and type of the event, resources associated with the event, and so on."""

    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The URL subdomain of the endpoint. For example, if the URL for Endpoint is
    https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is abcde.veo. When using Java, you must include
    auth-crt on the class path."""


class PutEventsRequestDict(TypedDict):
    entries: list[PutEventsRequestEntryDict]
    endpoint_id: NotRequired[str]
