from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRuleNamesByTarget(str, Enum):
    AWS_EVENTS_LIST_RULE_NAMES_BY_TARGET = "AWSEvents.ListRuleNamesByTarget"

    __str__ = str.__str__


XAmzTargetListRuleNamesByTargetOrStr: TypeAlias = Annotated[
    XAmzTargetListRuleNamesByTarget | str, open_enum_validator(XAmzTargetListRuleNamesByTarget)
]
