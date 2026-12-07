from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiDestinationStateDescribeApiDestinationResponse(str, Enum):
    """The state of the API destination retrieved."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ApiDestinationStateDescribeApiDestinationResponseOrStr: TypeAlias = Annotated[
    ApiDestinationStateDescribeApiDestinationResponse | str,
    open_enum_validator(ApiDestinationStateDescribeApiDestinationResponse),
]
