from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgePartnerEventSourceApi(str, Enum):
    AWS_EVENTS_CREATE_PARTNER_EVENT_SOURCE = "AWSEvents.CreatePartnerEventSource"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgePartnerEventSourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgePartnerEventSourceApi | str,
    open_enum_validator(XAmzTargetAmazonEventBridgePartnerEventSourceApi),
]
