from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationTypeUpdateConnectionRequest(str, Enum):
    """The type of authorization to use for the connection."""

    BASIC = "BASIC"
    OAUTH_CLIENT_CREDENTIALS = "OAUTH_CLIENT_CREDENTIALS"
    API_KEY = "API_KEY"

    __str__ = str.__str__


AuthorizationTypeUpdateConnectionRequestOrStr: TypeAlias = Annotated[
    AuthorizationTypeUpdateConnectionRequest | str, open_enum_validator(AuthorizationTypeUpdateConnectionRequest)
]
