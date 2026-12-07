from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeOperationsApi(str, Enum):
    AWS_EVENTS_ACTIVATE_EVENT_SOURCE = "AWSEvents.ActivateEventSource"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeOperationsApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeOperationsApi)
]
