from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartReplay(str, Enum):
    AWS_EVENTS_START_REPLAY = "AWSEvents.StartReplay"

    __str__ = str.__str__


XAmzTargetStartReplayOrStr: TypeAlias = Annotated[
    XAmzTargetStartReplay | str, open_enum_validator(XAmzTargetStartReplay)
]
