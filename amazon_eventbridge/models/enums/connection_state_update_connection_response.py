from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionStateUpdateConnectionResponse(str, Enum):
    """The state of the connection that was updated."""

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


ConnectionStateUpdateConnectionResponseOrStr: TypeAlias = Annotated[
    ConnectionStateUpdateConnectionResponse | str, open_enum_validator(ConnectionStateUpdateConnectionResponse)
]
