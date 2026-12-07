from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApiDestinationState(str, Enum):
    """The state of the API destination."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


ApiDestinationStateOrStr: TypeAlias = Annotated[ApiDestinationState | str, open_enum_validator(ApiDestinationState)]
