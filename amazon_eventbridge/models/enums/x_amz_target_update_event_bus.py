from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEventBus(str, Enum):
    AWS_EVENTS_UPDATE_EVENT_BUS = "AWSEvents.UpdateEventBus"

    __str__ = str.__str__


XAmzTargetUpdateEventBusOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEventBus | str, open_enum_validator(XAmzTargetUpdateEventBus)
]
