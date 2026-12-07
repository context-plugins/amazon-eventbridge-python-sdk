from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListEventSourcesRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """Specifying this limits the results to only those partner event sources with names that start with the specified
    prefix."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """Specifying this limits the number of results returned by this operation. The operation also returns a NextToken
    which you can use in a subsequent operation to retrieve the next set of results."""


class ListEventSourcesRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
