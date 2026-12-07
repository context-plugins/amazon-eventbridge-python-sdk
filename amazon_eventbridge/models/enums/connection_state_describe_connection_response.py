from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionStateDescribeConnectionResponse(str, Enum):
    """The state of the connection retrieved."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    AUTHORIZED = "AUTHORIZED"
    DEAUTHORIZED = "DEAUTHORIZED"
    AUTHORIZING = "AUTHORIZING"
    DEAUTHORIZING = "DEAUTHORIZING"
    ACTIVE = "ACTIVE"
    FAILED_CONNECTIVITY = "FAILED_CONNECTIVITY"

    __str__ = str.__str__


ConnectionStateDescribeConnectionResponseOrStr: TypeAlias = Annotated[
    ConnectionStateDescribeConnectionResponse | str, open_enum_validator(ConnectionStateDescribeConnectionResponse)
]
