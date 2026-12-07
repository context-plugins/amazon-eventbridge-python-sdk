from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEventBridgeEndpointApi(str, Enum):
    """The state of event replication."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StateAmazonEventBridgeEndpointApiOrStr: TypeAlias = Annotated[
    StateAmazonEventBridgeEndpointApi | str, open_enum_validator(StateAmazonEventBridgeEndpointApi)
]
