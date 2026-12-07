from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict


class ListEndpointsResponse(SdkBaseModel):
    endpoints: Optional[list[Endpoint]] = Field(default=UNSET, alias="Endpoints")
    """The endpoints returned by the call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token indicating there are more results available. If there are no more results, no token is included in the
    response. The value of nextToken is a unique pagination token for each page. To retrieve the next page of results,
    make the call again using the returned token. Keep all other arguments unchanged. Using an expired pagination token
    results in an HTTP 400 InvalidToken error."""


class ListEndpointsResponseDict(TypedDict):
    endpoints: NotRequired[list[EndpointDict]]
    next_token: NotRequired[str]
