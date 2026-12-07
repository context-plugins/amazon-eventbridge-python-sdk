from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateEventBus(str, Enum):
    AWS_EVENTS_CREATE_EVENT_BUS = "AWSEvents.CreateEventBus"

    __str__ = str.__str__


XAmzTargetCreateEventBusOrStr: TypeAlias = Annotated[
    XAmzTargetCreateEventBus | str, open_enum_validator(XAmzTargetCreateEventBus)
]
