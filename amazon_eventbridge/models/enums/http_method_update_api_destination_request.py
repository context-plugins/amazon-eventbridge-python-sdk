from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpMethodUpdateApiDestinationRequest(str, Enum):
    """The method to use for the API destination."""

    POST = "POST"
    GET = "GET"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"

    __str__ = str.__str__


HttpMethodUpdateApiDestinationRequestOrStr: TypeAlias = Annotated[
    HttpMethodUpdateApiDestinationRequest | str, open_enum_validator(HttpMethodUpdateApiDestinationRequest)
]
