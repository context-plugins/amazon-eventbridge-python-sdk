from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeReplayRequest(SdkBaseModel):
    replay_name: str = Field(alias="ReplayName")
    """The name of the replay to retrieve."""


class DescribeReplayRequestDict(TypedDict):
    replay_name: str
