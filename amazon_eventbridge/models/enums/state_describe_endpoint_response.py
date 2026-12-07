from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDescribeEndpointResponse(str, Enum):
    """The current state of the endpoint you asked for information about."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StateDescribeEndpointResponseOrStr: TypeAlias = Annotated[
    StateDescribeEndpointResponse | str, open_enum_validator(StateDescribeEndpointResponse)
]
