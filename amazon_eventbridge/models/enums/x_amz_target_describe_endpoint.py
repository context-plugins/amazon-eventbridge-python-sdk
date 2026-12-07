from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeEndpoint(str, Enum):
    AWS_EVENTS_DESCRIBE_ENDPOINT = "AWSEvents.DescribeEndpoint"

    __str__ = str.__str__


XAmzTargetDescribeEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeEndpoint | str, open_enum_validator(XAmzTargetDescribeEndpoint)
]
