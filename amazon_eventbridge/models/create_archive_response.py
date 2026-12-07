from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_create_archive_response import StateCreateArchiveResponseOrStr


class CreateArchiveResponse(SdkBaseModel):
    archive_arn: Optional[str] = Field(default=UNSET, alias="ArchiveArn")
    """The ARN of the archive that was created."""

    state: Optional[StateCreateArchiveResponseOrStr] = Field(default=UNSET, alias="State")
    """The state of the archive that was created."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the archive is in the state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the archive was created."""


class CreateArchiveResponseDict(TypedDict):
    archive_arn: NotRequired[str]
    state: NotRequired[StateCreateArchiveResponseOrStr]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
