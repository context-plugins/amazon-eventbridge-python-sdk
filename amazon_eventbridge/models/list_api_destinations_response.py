from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_destination import ApiDestination, ApiDestinationDict


class ListApiDestinationsResponse(SdkBaseModel):
    api_destinations: Optional[list[ApiDestination]] = Field(default=UNSET, alias="ApiDestinations")
    """An array that includes information about each API destination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token indicating there are more results available. If there are no more results, no token is included in the
    response. The value of nextToken is a unique pagination token for each page. To retrieve the next page of results,
    make the call again using the returned token. Keep all other arguments unchanged. Using an expired pagination token
    results in an HTTP 400 InvalidToken error."""


class ListApiDestinationsResponseDict(TypedDict):
    api_destinations: NotRequired[list[ApiDestinationDict]]
    next_token: NotRequired[str]
