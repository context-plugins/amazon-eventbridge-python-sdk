from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.api_destination_state_create_api_destination_response import (
    ApiDestinationStateCreateApiDestinationResponseOrStr,
)


class CreateApiDestinationResponse(SdkBaseModel):
    api_destination_arn: Optional[str] = Field(default=UNSET, alias="ApiDestinationArn")
    """The ARN of the API destination that was created by the request."""

    api_destination_state: Optional[ApiDestinationStateCreateApiDestinationResponseOrStr] = Field(
        default=UNSET, alias="ApiDestinationState"
    )
    """The state of the API destination that was created by the request."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp indicating the time that the API destination was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp indicating the time that the API destination was last modified."""


class CreateApiDestinationResponseDict(TypedDict):
    api_destination_arn: NotRequired[str]
    api_destination_state: NotRequired[ApiDestinationStateCreateApiDestinationResponseOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
