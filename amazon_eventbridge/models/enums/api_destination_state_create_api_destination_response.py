from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiDestinationStateCreateApiDestinationResponse(str, Enum):
    """The state of the API destination that was created by the request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ApiDestinationStateCreateApiDestinationResponseOrStr: TypeAlias = Annotated[
    ApiDestinationStateCreateApiDestinationResponse | str,
    open_enum_validator(ApiDestinationStateCreateApiDestinationResponse),
]
