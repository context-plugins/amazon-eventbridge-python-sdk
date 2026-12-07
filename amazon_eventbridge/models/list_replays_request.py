from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_variant_ogvhei import StateVariantOgvheiOrStr


class ListReplaysRequest(SdkBaseModel):
    name_prefix: Optional[str] = Field(default=UNSET, alias="NamePrefix")
    """A name prefix to filter the replays returned. Only replays with name that match the prefix are returned."""

    state: Optional[StateVariantOgvheiOrStr] = Field(default=UNSET, alias="State")
    """The state of the replay."""

    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the archive from which the events are replayed."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned by a previous call, which you can use to retrieve the next set of results. The value of
    nextToken is a unique pagination token for each page. To retrieve the next page of results, make the call again
    using the returned token. Keep all other arguments unchanged. Using an expired pagination token results in an HTTP
    400 InvalidToken error."""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of replays to retrieve."""


class ListReplaysRequestDict(TypedDict):
    name_prefix: NotRequired[str]
    state: NotRequired[StateVariantOgvheiOrStr]
    event_source_arn: NotRequired[str]
    next_token: NotRequired[str]
    limit: NotRequired[int]
