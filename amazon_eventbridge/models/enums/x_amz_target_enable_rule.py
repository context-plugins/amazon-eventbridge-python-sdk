from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableRule(str, Enum):
    AWS_EVENTS_ENABLE_RULE = "AWSEvents.EnableRule"

    __str__ = str.__str__


XAmzTargetEnableRuleOrStr: TypeAlias = Annotated[XAmzTargetEnableRule | str, open_enum_validator(XAmzTargetEnableRule)]
