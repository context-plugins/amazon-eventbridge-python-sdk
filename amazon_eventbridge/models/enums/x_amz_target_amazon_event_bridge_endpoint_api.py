from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeEndpointApi(str, Enum):
    AWS_EVENTS_CREATE_ENDPOINT = "AWSEvents.CreateEndpoint"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeEndpointApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeEndpointApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeEndpointApi)
]
