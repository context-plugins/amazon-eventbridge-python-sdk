from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_variant_ogvhei import StateVariantOgvheiOrStr


class StartReplayResponse(SdkBaseModel):
    replay_arn: Optional[str] = Field(default=UNSET, alias="ReplayArn")
    """The ARN of the replay."""

    state: Optional[StateVariantOgvheiOrStr] = Field(default=UNSET, alias="State")
    """The state of the replay."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the replay is in the state."""

    replay_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReplayStartTime")
    """The time at which the replay started."""


class StartReplayResponseDict(TypedDict):
    replay_arn: NotRequired[str]
    state: NotRequired[StateVariantOgvheiOrStr]
    state_reason: NotRequired[str]
    replay_start_time: NotRequired[RFC3339DateTime]
