from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPermission(str, Enum):
    AWS_EVENTS_PUT_PERMISSION = "AWSEvents.PutPermission"

    __str__ = str.__str__


XAmzTargetPutPermissionOrStr: TypeAlias = Annotated[
    XAmzTargetPutPermission | str, open_enum_validator(XAmzTargetPutPermission)
]
