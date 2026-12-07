from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEndpointsRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """A value that will return a subset of the endpoints associated with this account. For example, "NamePrefix": "ABC"
    will return all endpoints with "ABC" in the name."""

    home_region: Optional[str] = Field(default=UNSET, alias="HomeRegion")
    """The primary Region of the endpoints associated with this account. For example "HomeRegion": "us-east-1"."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results returned by the call."""


class ListEndpointsRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    home_region: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
