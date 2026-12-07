from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeApiDestination(str, Enum):
    AWS_EVENTS_DESCRIBE_API_DESTINATION = "AWSEvents.DescribeApiDestination"

    __str__ = str.__str__


XAmzTargetDescribeApiDestinationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeApiDestination | str, open_enum_validator(XAmzTargetDescribeApiDestination)
]
