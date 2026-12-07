from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpMethodCreateApiDestinationRequest(str, Enum):
    """The method to use for the request to the HTTP invocation endpoint."""

    POST = "POST"
    GET = "GET"
    HEAD = "HEAD"
    OPTIONS = "OPTIONS"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"

    __str__ = str.__str__


HttpMethodCreateApiDestinationRequestOrStr: TypeAlias = Annotated[
    HttpMethodCreateApiDestinationRequest | str, open_enum_validator(HttpMethodCreateApiDestinationRequest)
]
