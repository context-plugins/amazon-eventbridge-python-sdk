from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeEventBusesApi(str, Enum):
    AWS_EVENTS_LIST_EVENT_BUSES = "AWSEvents.ListEventBuses"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeEventBusesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeEventBusesApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeEventBusesApi)
]
