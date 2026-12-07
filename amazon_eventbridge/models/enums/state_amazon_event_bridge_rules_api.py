from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEventBridgeRulesApi(str, Enum):
    """Specifies whether the rule is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS = "ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS"

    __str__ = str.__str__


StateAmazonEventBridgeRulesApiOrStr: TypeAlias = Annotated[
    StateAmazonEventBridgeRulesApi | str, open_enum_validator(StateAmazonEventBridgeRulesApi)
]
