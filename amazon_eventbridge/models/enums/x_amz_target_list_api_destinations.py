from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListApiDestinations(str, Enum):
    AWS_EVENTS_LIST_API_DESTINATIONS = "AWSEvents.ListApiDestinations"

    __str__ = str.__str__


XAmzTargetListApiDestinationsOrStr: TypeAlias = Annotated[
    XAmzTargetListApiDestinations | str, open_enum_validator(XAmzTargetListApiDestinations)
]
