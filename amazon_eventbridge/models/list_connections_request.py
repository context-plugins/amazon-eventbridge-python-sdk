from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_state import ConnectionStateOrStr


class ListConnectionsRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """A name prefix to filter results returned. Only connections with a name that starts with the prefix are
    returned."""

    connection_state: Optional[ConnectionStateOrStr] = Field(default=UNSET, alias="ConnectionState")
    """The state of the connection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of connections to return."""


class ListConnectionsRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    connection_state: NotRequired[ConnectionStateOrStr]
    next_token: NotRequired[str]
    limit: NotRequired[int]
