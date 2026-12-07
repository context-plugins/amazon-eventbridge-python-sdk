from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelReplayRequest(SdkBaseModel):
    replay_name: str = Field(alias="ReplayName")
    """The name of the replay to cancel."""


class CancelReplayRequestDict(TypedDict):
    replay_name: str
