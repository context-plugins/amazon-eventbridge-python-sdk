from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.connection_state_delete_connection_response import ConnectionStateDeleteConnectionResponseOrStr


class DeleteConnectionResponse(SdkBaseModel):
    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection that was deleted."""

    connection_state: Optional[ConnectionStateDeleteConnectionResponseOrStr] = Field(
        default=UNSET, alias="ConnectionState"
    )
    """The state of the connection before it was deleted."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the connection was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the connection was last modified before it was deleted."""

    last_authorized_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthorizedTime")
    """A time stamp for the time that the connection was last authorized before it wa deleted."""


class DeleteConnectionResponseDict(TypedDict):
    connection_arn: NotRequired[str]
    connection_state: NotRequired[ConnectionStateDeleteConnectionResponseOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_authorized_time: NotRequired[RFC3339DateTime]
