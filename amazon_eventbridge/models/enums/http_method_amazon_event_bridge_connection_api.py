from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpMethodAmazonEventBridgeConnectionApi(str, Enum):
    """The method used to connect to the HTTP endpoint."""

    GET = "GET"
    POST = "POST"
    PUT = "PUT"

    __str__ = str.__str__


HttpMethodAmazonEventBridgeConnectionApiOrStr: TypeAlias = Annotated[
    HttpMethodAmazonEventBridgeConnectionApi | str, open_enum_validator(HttpMethodAmazonEventBridgeConnectionApi)
]
