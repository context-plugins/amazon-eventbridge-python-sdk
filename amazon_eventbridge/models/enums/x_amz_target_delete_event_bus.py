from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEventBus(str, Enum):
    AWS_EVENTS_DELETE_EVENT_BUS = "AWSEvents.DeleteEventBus"

    __str__ = str.__str__


XAmzTargetDeleteEventBusOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEventBus | str, open_enum_validator(XAmzTargetDeleteEventBus)
]
