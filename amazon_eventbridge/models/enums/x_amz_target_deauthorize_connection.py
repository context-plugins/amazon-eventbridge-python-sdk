from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeauthorizeConnection(str, Enum):
    AWS_EVENTS_DEAUTHORIZE_CONNECTION = "AWSEvents.DeauthorizeConnection"

    __str__ = str.__str__


XAmzTargetDeauthorizeConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeauthorizeConnection | str, open_enum_validator(XAmzTargetDeauthorizeConnection)
]
