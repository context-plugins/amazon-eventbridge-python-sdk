from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePartnerEventSource(str, Enum):
    AWS_EVENTS_DESCRIBE_PARTNER_EVENT_SOURCE = "AWSEvents.DescribePartnerEventSource"

    __str__ = str.__str__


XAmzTargetDescribePartnerEventSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePartnerEventSource | str, open_enum_validator(XAmzTargetDescribePartnerEventSource)
]
