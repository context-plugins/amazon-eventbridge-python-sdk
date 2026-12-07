from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPartnerEventSourcesRequest(SdkBaseModel):
    name_prefix: str = Field(alias="NamePrefix")
    """If you specify this, the results are limited to only those partner event sources that start with the string you
    specify."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """pecifying this limits the number of results returned by this operation. The operation also returns a NextToken
    which you can use in a subsequent operation to retrieve the next set of results."""


class ListPartnerEventSourcesRequestDict(TypedDict):
    name_prefix: str
    next_token: NotRequired[str]
    limit: NotRequired[int]
