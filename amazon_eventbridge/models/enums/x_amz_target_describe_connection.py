from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeConnection(str, Enum):
    AWS_EVENTS_DESCRIBE_CONNECTION = "AWSEvents.DescribeConnection"

    __str__ = str.__str__


XAmzTargetDescribeConnectionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeConnection | str, open_enum_validator(XAmzTargetDescribeConnection)
]
