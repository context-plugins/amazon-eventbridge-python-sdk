from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRules(str, Enum):
    AWS_EVENTS_LIST_RULES = "AWSEvents.ListRules"

    __str__ = str.__str__


XAmzTargetListRulesOrStr: TypeAlias = Annotated[XAmzTargetListRules | str, open_enum_validator(XAmzTargetListRules)]
