from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReplay(str, Enum):
    AWS_EVENTS_DESCRIBE_REPLAY = "AWSEvents.DescribeReplay"

    __str__ = str.__str__


XAmzTargetDescribeReplayOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReplay | str, open_enum_validator(XAmzTargetDescribeReplay)
]
