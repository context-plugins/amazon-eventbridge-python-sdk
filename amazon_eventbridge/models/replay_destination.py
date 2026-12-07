from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplayDestination(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of the event bus to replay event to. You can replay events only to the event bus specified to create the
    archive."""

    filter_arns: Optional[list[str]] = Field(default=UNSET, alias="FilterArns")
    """A list of ARNs for rules to replay events to."""


class ReplayDestinationDict(TypedDict):
    arn: str
    filter_arns: NotRequired[list[str]]
