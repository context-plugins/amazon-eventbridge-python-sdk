from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteApiDestination(str, Enum):
    AWS_EVENTS_DELETE_API_DESTINATION = "AWSEvents.DeleteApiDestination"

    __str__ = str.__str__


XAmzTargetDeleteApiDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteApiDestination | str, open_enum_validator(XAmzTargetDeleteApiDestination)
]
