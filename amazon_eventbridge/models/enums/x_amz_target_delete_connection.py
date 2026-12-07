from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteConnection(str, Enum):
    AWS_EVENTS_DELETE_CONNECTION = "AWSEvents.DeleteConnection"

    __str__ = str.__str__


XAmzTargetDeleteConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteConnection | str, open_enum_validator(XAmzTargetDeleteConnection)
]
