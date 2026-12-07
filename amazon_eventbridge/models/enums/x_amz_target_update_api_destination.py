from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateApiDestination(str, Enum):
    AWS_EVENTS_UPDATE_API_DESTINATION = "AWSEvents.UpdateApiDestination"

    __str__ = str.__str__


XAmzTargetUpdateApiDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateApiDestination | str, open_enum_validator(XAmzTargetUpdateApiDestination)
]
