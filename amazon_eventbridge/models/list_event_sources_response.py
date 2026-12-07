from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_source import EventSource, EventSourceDict


class ListEventSourcesResponse(SdkBaseModel):
    event_sources: Optional[list[EventSource]] = Field(default=UNSET, alias="EventSources")
    """The list of event sources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token indicating there are more results available. If there are no more results, no token is included in the
    response. The value of nextToken is a unique pagination token for each page. To retrieve the next page of results,
    make the call again using the returned token. Keep all other arguments unchanged. Using an expired pagination token
    results in an HTTP 400 InvalidToken error."""


class ListEventSourcesResponseDict(TypedDict):
    event_sources: NotRequired[list[EventSourceDict]]
    next_token: NotRequired[str]
