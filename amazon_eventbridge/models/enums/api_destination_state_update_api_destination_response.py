from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiDestinationStateUpdateApiDestinationResponse(str, Enum):
    """The state of the API destination that was updated."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ApiDestinationStateUpdateApiDestinationResponseOrStr: TypeAlias = Annotated[
    ApiDestinationStateUpdateApiDestinationResponse | str,
    open_enum_validator(ApiDestinationStateUpdateApiDestinationResponse),
]
