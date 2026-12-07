from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_variant_uhazkk import StateVariantUhazkkOrStr


class UpdateArchiveResponse(SdkBaseModel):
    archive_arn: Optional[str] = Field(default=UNSET, alias="ArchiveArn")
    """The ARN of the archive."""

    state: Optional[StateVariantUhazkkOrStr] = Field(default=UNSET, alias="State")
    """The state of the archive."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the archive is in the current state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the archive was updated."""


class UpdateArchiveResponseDict(TypedDict):
    archive_arn: NotRequired[str]
    state: NotRequired[StateVariantUhazkkOrStr]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
