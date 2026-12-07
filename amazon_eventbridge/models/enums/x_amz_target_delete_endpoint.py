from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteEndpoint(str, Enum):
    AWS_EVENTS_DELETE_ENDPOINT = "AWSEvents.DeleteEndpoint"

    __str__ = str.__str__


XAmzTargetDeleteEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteEndpoint | str, open_enum_validator(XAmzTargetDeleteEndpoint)
]
