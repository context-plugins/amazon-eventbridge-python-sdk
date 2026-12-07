from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionStateDeleteConnectionResponse(str, Enum):
    """The state of the connection before it was deleted."""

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


ConnectionStateDeleteConnectionResponseOrStr: TypeAlias = Annotated[
    ConnectionStateDeleteConnectionResponse | str, open_enum_validator(ConnectionStateDeleteConnectionResponse)
]
