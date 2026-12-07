from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEndpoints(str, Enum):
    AWS_EVENTS_LIST_ENDPOINTS = "AWSEvents.ListEndpoints"

    __str__ = str.__str__


XAmzTargetListEndpointsOrStr: TypeAlias = Annotated[
    XAmzTargetListEndpoints | str, open_enum_validator(XAmzTargetListEndpoints)
]
