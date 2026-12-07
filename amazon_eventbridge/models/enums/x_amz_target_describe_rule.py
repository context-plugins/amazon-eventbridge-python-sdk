from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeRule(str, Enum):
    AWS_EVENTS_DESCRIBE_RULE = "AWSEvents.DescribeRule"

    __str__ = str.__str__


XAmzTargetDescribeRuleOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeRule | str, open_enum_validator(XAmzTargetDescribeRule)
]
