from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEventSource(str, Enum):
    AWS_EVENTS_DESCRIBE_EVENT_SOURCE = "AWSEvents.DescribeEventSource"

    __str__ = str.__str__


XAmzTargetDescribeEventSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEventSource | str, open_enum_validator(XAmzTargetDescribeEventSource)
]
