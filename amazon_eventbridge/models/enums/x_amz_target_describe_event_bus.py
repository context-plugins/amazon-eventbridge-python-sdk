from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventBus(str, Enum):
    AWS_EVENTS_DESCRIBE_EVENT_BUS = "AWSEvents.DescribeEventBus"

    __str__ = str.__str__


XAmzTargetDescribeEventBusOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventBus | str, open_enum_validator(XAmzTargetDescribeEventBus)
]
