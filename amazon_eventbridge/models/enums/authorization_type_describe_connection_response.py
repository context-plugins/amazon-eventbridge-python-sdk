from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationTypeDescribeConnectionResponse(str, Enum):
    """The type of authorization specified for the connection."""

    BASIC = "BASIC"
    OAUTH_CLIENT_CREDENTIALS = "OAUTH_CLIENT_CREDENTIALS"
    API_KEY = "API_KEY"

    __str__ = str.__str__


AuthorizationTypeDescribeConnectionResponseOrStr: TypeAlias = Annotated[
    AuthorizationTypeDescribeConnectionResponse | str, open_enum_validator(AuthorizationTypeDescribeConnectionResponse)
]
