from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationTypeCreateConnectionRequest(str, Enum):
    """The type of authorization to use for the connection. OAUTH tokens are refreshed when a 401 or 407 response is
    returned."""

    BASIC = "BASIC"
    OAUTH_CLIENT_CREDENTIALS = "OAUTH_CLIENT_CREDENTIALS"
    API_KEY = "API_KEY"

    __str__ = str.__str__


AuthorizationTypeCreateConnectionRequestOrStr: TypeAlias = Annotated[
    AuthorizationTypeCreateConnectionRequest | str, open_enum_validator(AuthorizationTypeCreateConnectionRequest)
]
