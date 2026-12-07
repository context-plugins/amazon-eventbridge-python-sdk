from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePartnerEventSourceResponse(SdkBaseModel):
    event_source_arn: Optional[str] = Field(default=UNSET, alias="EventSourceArn")
    """The ARN of the partner event source."""


class CreatePartnerEventSourceResponseDict(TypedDict):
    event_source_arn: NotRequired[str]
