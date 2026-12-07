from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpMethodCreateConnectionOAuthRequestParameters(str, Enum):
    """The method to use for the authorization request."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"

    __str__ = str.__str__


HttpMethodCreateConnectionOAuthRequestParametersOrStr: TypeAlias = Annotated[
    HttpMethodCreateConnectionOAuthRequestParameters | str,
    open_enum_validator(HttpMethodCreateConnectionOAuthRequestParameters),
]
