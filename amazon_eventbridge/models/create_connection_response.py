from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.connection_state_create_connection_response import ConnectionStateCreateConnectionResponseOrStr


class CreateConnectionResponse(SdkBaseModel):
    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection that was created by the request."""

    connection_state: Optional[ConnectionStateCreateConnectionResponseOrStr] = Field(
        default=UNSET, alias="ConnectionState"
    )
    """The state of the connection that was created by the request."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the connection was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the connection was last updated."""


class CreateConnectionResponseDict(TypedDict):
    connection_arn: NotRequired[str]
    connection_state: NotRequired[ConnectionStateCreateConnectionResponseOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
