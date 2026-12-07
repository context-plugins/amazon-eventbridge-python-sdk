from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeConnectionApi(str, Enum):
    AWS_EVENTS_CREATE_CONNECTION = "AWSEvents.CreateConnection"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeConnectionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeConnectionApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeConnectionApi)
]
