from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReplays(str, Enum):
    AWS_EVENTS_LIST_REPLAYS = "AWSEvents.ListReplays"

    __str__ = str.__str__


XAmzTargetListReplaysOrStr: TypeAlias = Annotated[
    XAmzTargetListReplays | str, open_enum_validator(XAmzTargetListReplays)
]
