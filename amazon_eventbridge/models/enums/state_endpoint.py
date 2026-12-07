from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateEndpoint(str, Enum):
    """The current state of the endpoint."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StateEndpointOrStr: TypeAlias = Annotated[StateEndpoint | str, open_enum_validator(StateEndpoint)]
