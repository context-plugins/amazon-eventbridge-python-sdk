from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListConnections(str, Enum):
    AWS_EVENTS_LIST_CONNECTIONS = "AWSEvents.ListConnections"

    __str__ = str.__str__


XAmzTargetListConnectionsOrStr: TypeAlias = Annotated[
    XAmzTargetListConnections | str, open_enum_validator(XAmzTargetListConnections)
]
