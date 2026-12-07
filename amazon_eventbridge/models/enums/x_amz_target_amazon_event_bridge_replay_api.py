from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeReplayApi(str, Enum):
    AWS_EVENTS_CANCEL_REPLAY = "AWSEvents.CancelReplay"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeReplayApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeReplayApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeReplayApi)
]
