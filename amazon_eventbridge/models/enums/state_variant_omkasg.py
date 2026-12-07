from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVariantOmkasg(str, Enum):
    """The state of the rule. Valid values include: DISABLED: The rule is disabled. EventBridge does not match any
    events against the rule. ENABLED: The rule is enabled. EventBridge matches events against the rule, except for
    Amazon Web Services management events delivered through CloudTrail. ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS:
    The rule is enabled for all events, including Amazon Web Services management events delivered through CloudTrail.
    Management events provide visibility into management operations that are performed on resources in your Amazon Web
    Services account. These are also know"""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"
    ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS = "ENABLED_WITH_ALL_CLOUDTRAIL_MANAGEMENT_EVENTS"

    __str__ = str.__str__


StateVariantOmkasgOrStr: TypeAlias = Annotated[StateVariantOmkasg | str, open_enum_validator(StateVariantOmkasg)]
