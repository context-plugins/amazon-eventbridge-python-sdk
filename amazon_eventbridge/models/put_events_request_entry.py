from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PutEventsRequestEntry(SdkBaseModel):
    time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Time")
    """The time stamp of the event, per RFC3339. If no time stamp is provided, the time stamp of the PutEvents call is
    used."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source of the event. Detail, DetailType, and Source are required for EventBridge to successfully send an
    event to an event bus. If you include event entries in a request that do not include each of those properties,
    EventBridge fails that entry. If you submit a request in which none of the entries have each of these properties,
    EventBridge fails the entire request."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any
    number, including zero, may be present."""

    detail_type: Optional[str] = Field(default=UNSET, alias="DetailType")
    """Free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event detail.
    Detail, DetailType, and Source are required for EventBridge to successfully send an event to an event bus. If you
    include event entries in a request that do not include each of those properties, EventBridge fails that entry. If
    you submit a request in which none of the entries have each of these properties, EventBridge fails the entire
    request."""

    detail: Optional[str] = Field(default=UNSET, alias="Detail")
    """A valid JSON object. There is no other schema imposed. The JSON object may contain fields and nested sub-objects.
    Detail, DetailType, and Source are required for EventBridge to successfully send an event to an event bus. If you
    include event entries in a request that do not include each of those properties, EventBridge fails that entry. If
    you submit a request in which none of the entries have each of these properties, EventBridge fails the entire
    request."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus to receive the event. Only the rules that are associated with this event bus are
    used to match the event. If you omit this, the default event bus is used. If you're using a global endpoint with a
    custom bus, you can enter either the name or Amazon Resource Name (ARN) of the event bus in either the primary or
    secondary Region here. EventBridge then determines the corresponding event bus in the other Region based on the
    endpoint referenced by the EndpointId. Specifying the event bus ARN is preferred."""

    trace_header: Optional[str] = Field(default=UNSET, alias="TraceHeader")
    """An X-Ray trace header, which is an http header (X-Amzn-Trace-Id) that contains the trace-id associated with the
    event. To learn more about X-Ray trace headers, see Tracing header in the X-Ray Developer Guide."""


class PutEventsRequestEntryDict(TypedDict):
    time: NotRequired[RFC3339DateTime]
    source: NotRequired[str]
    resources: NotRequired[list[str]]
    detail_type: NotRequired[str]
    detail: NotRequired[str]
    event_bus_name: NotRequired[str]
    trace_header: NotRequired[str]
