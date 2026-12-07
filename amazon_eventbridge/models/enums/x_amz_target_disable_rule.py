from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableRule(str, Enum):
    AWS_EVENTS_DISABLE_RULE = "AWSEvents.DisableRule"

    __str__ = str.__str__


XAmzTargetDisableRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDisableRule | str, open_enum_validator(XAmzTargetDisableRule)
]
