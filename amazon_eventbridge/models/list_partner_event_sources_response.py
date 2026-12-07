from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .partner_event_source import PartnerEventSource, PartnerEventSourceDict


class ListPartnerEventSourcesResponse(SdkBaseModel):
    partner_event_sources: Optional[list[PartnerEventSource]] = Field(default=UNSET, alias="PartnerEventSources")
    """The list of partner event sources returned by the operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token indicating there are more results available. If there are no more results, no token is included in the
    response. The value of nextToken is a unique pagination token for each page. To retrieve the next page of results,
    make the call again using the returned token. Keep all other arguments unchanged. Using an expired pagination token
    results in an HTTP 400 InvalidToken error."""


class ListPartnerEventSourcesResponseDict(TypedDict):
    partner_event_sources: NotRequired[list[PartnerEventSourceDict]]
    next_token: NotRequired[str]
