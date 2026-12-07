from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEventBridgeOperationsApi(str, Enum):
    """The state of the event source. If it is ACTIVE, you have already created a matching event bus for this event
    source, and that event bus is active. If it is PENDING, either you haven't yet created a matching event bus, or that
    event bus is deactivated. If it is DELETED, you have created a matching event bus, but the event source has since
    been deleted."""

    PENDING = "PENDING"
    ACTIVE = "ACTIVE"
    DELETED = "DELETED"

    __str__ = str.__str__


StateAmazonEventBridgeOperationsApiOrStr: TypeAlias = Annotated[
    StateAmazonEventBridgeOperationsApi | str, open_enum_validator(StateAmazonEventBridgeOperationsApi)
]
