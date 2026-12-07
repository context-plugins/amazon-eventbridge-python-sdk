from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeactivateEventSource(str, Enum):
    AWS_EVENTS_DEACTIVATE_EVENT_SOURCE = "AWSEvents.DeactivateEventSource"

    __str__ = str.__str__


XAmzTargetDeactivateEventSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDeactivateEventSource | str, open_enum_validator(XAmzTargetDeactivateEventSource)
]
