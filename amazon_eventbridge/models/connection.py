from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.authorization_type import AuthorizationTypeOrStr
from .enums.connection_state import ConnectionStateOrStr


class Connection(SdkBaseModel):
    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the connection."""

    connection_state: Optional[ConnectionStateOrStr] = Field(default=UNSET, alias="ConnectionState")
    """The state of the connection."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the connection is in the connection state."""

    authorization_type: Optional[AuthorizationTypeOrStr] = Field(default=UNSET, alias="AuthorizationType")
    """The authorization type specified for the connection. OAUTH tokens are refreshed when a 401 or 407 response is
    returned."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the connection was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the connection was last modified."""

    last_authorized_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthorizedTime")
    """A time stamp for the time that the connection was last authorized."""


class ConnectionDict(TypedDict):
    connection_arn: NotRequired[str]
    name: NotRequired[str]
    connection_state: NotRequired[ConnectionStateOrStr]
    state_reason: NotRequired[str]
    authorization_type: NotRequired[AuthorizationTypeOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_authorized_time: NotRequired[RFC3339DateTime]
