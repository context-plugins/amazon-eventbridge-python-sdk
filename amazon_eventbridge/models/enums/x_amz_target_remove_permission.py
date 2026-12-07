from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemovePermission(str, Enum):
    AWS_EVENTS_REMOVE_PERMISSION = "AWSEvents.RemovePermission"

    __str__ = str.__str__


XAmzTargetRemovePermissionOrStr: TypeAlias = Annotated[
    XAmzTargetRemovePermission | str, open_enum_validator(XAmzTargetRemovePermission)
]
