from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateConnection(str, Enum):
    AWS_EVENTS_UPDATE_CONNECTION = "AWSEvents.UpdateConnection"

    __str__ = str.__str__


XAmzTargetUpdateConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateConnection | str, open_enum_validator(XAmzTargetUpdateConnection)
]
