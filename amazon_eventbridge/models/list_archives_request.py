from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_uhazkk import StateVariantUhazkkOrStr


class ListArchivesRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """A name prefix to filter the archives returned. Only archives with name that match the prefix are returned."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the event source associated with the archive."""

    state: Optional[StateVariantUhazkkOrStr] = Field(default=UNSET, alias="State")
    """The state of the archive."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of results to return."""


class ListArchivesRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    event_source_arn: NotRequired[str]
    state: NotRequired[StateVariantUhazkkOrStr]
    next_token: NotRequired[str]
    limit: NotRequired[int]
