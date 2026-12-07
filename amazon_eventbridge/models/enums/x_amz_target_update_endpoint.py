from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateEndpoint(str, Enum):
    AWS_EVENTS_UPDATE_ENDPOINT = "AWSEvents.UpdateEndpoint"

    __str__ = str.__str__


XAmzTargetUpdateEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateEndpoint | str, open_enum_validator(XAmzTargetUpdateEndpoint)
]
