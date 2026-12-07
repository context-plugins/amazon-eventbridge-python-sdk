from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.api_destination_state_update_api_destination_response import (
    ApiDestinationStateUpdateApiDestinationResponseOrStr,
)


class UpdateApiDestinationResponse(SdkBaseModel):
    api_destination_arn: Optional[str] = Field(default=UNSET, alias="ApiDestinationArn")
    """The ARN of the API destination that was updated."""

    api_destination_state: Optional[ApiDestinationStateUpdateApiDestinationResponseOrStr] = Field(
        default=UNSET, alias="ApiDestinationState"
    )
    """The state of the API destination that was updated."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the API destination was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the API destination was last modified."""


class UpdateApiDestinationResponseDict(TypedDict):
    api_destination_arn: NotRequired[str]
    api_destination_state: NotRequired[ApiDestinationStateUpdateApiDestinationResponseOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
