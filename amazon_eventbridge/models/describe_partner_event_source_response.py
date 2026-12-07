from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribePartnerEventSourceResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the event source."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event source."""


class DescribePartnerEventSourceResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
