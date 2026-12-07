from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEventBridgeReplayApi(str, Enum):
    """The current state of the replay."""

    STARTING = "STARTING"
    RUNNING = "RUNNING"
    CANCELLING = "CANCELLING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateAmazonEventBridgeReplayApiOrStr: TypeAlias = Annotated[
    StateAmazonEventBridgeReplayApi | str, open_enum_validator(StateAmazonEventBridgeReplayApi)
]
