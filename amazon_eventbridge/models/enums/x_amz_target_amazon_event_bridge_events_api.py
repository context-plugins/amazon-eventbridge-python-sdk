from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeEventsApi(str, Enum):
    AWS_EVENTS_PUT_EVENTS = "AWSEvents.PutEvents"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeEventsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeEventsApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeEventsApi)
]
