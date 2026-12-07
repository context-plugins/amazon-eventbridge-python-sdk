from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRulesRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """The prefix matching the rule name."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name or ARN of the event bus to list the rules for. If you omit this, the default event bus is used."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return."""


class ListRulesRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    event_bus_name: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
