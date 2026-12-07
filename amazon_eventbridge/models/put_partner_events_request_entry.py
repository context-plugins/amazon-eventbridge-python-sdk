from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PutPartnerEventsRequestEntry(SdkBaseModel):
    time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Time")
    """The date and time of the event."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The event source that is generating the entry. Detail, DetailType, and Source are required for EventBridge to
    successfully send an event to an event bus. If you include event entries in a request that do not include each of
    those properties, EventBridge fails that entry. If you submit a request in which none of the entries have each of
    these properties, EventBridge fails the entire request."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any
    number, including zero, may be present."""

    detail_type: Optional[str] = Field(default=UNSET, alias="DetailType")
    """A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail.
    Detail, DetailType, and Source are required for EventBridge to successfully send an event to an event bus. If you
    include event entries in a request that do not include each of those properties, EventBridge fails that entry. If
    you submit a request in which none of the entries have each of these properties, EventBridge fails the entire
    request."""

    detail: Optional[str] = Field(default=UNSET, alias="Detail")
    """A valid JSON string. There is no other schema imposed. The JSON string may contain fields and nested sub-objects.
    Detail, DetailType, and Source are required for EventBridge to successfully send an event to an event bus. If you
    include event entries in a request that do not include each of those properties, EventBridge fails that entry. If
    you submit a request in which none of the entries have each of these properties, EventBridge fails the entire
    request."""


class PutPartnerEventsRequestEntryDict(TypedDict):
    time: NotRequired[RFC3339DateTime]
    source: NotRequired[str]
    resources: NotRequired[list[str]]
    detail_type: NotRequired[str]
    detail: NotRequired[str]
