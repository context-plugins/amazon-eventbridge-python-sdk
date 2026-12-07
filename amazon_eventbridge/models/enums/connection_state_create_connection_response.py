from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionStateCreateConnectionResponse(str, Enum):
    """The state of the connection that was created by the request."""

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


ConnectionStateCreateConnectionResponseOrStr: TypeAlias = Annotated[
    ConnectionStateCreateConnectionResponse | str, open_enum_validator(ConnectionStateCreateConnectionResponse)
]
