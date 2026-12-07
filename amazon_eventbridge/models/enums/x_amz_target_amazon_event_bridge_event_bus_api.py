from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeEventBusApi(str, Enum):
    AWS_EVENTS_CREATE_EVENT_BUS = "AWSEvents.CreateEventBus"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeEventBusApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeEventBusApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeEventBusApi)
]
