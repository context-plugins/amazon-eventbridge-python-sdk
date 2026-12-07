from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCreateEndpointResponse(str, Enum):
    """The state of the endpoint that was created by this request."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StateCreateEndpointResponseOrStr: TypeAlias = Annotated[
    StateCreateEndpointResponse | str, open_enum_validator(StateCreateEndpointResponse)
]
