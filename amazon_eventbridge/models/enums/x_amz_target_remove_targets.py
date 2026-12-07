from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveTargets(str, Enum):
    AWS_EVENTS_REMOVE_TARGETS = "AWSEvents.RemoveTargets"

    __str__ = str.__str__


XAmzTargetRemoveTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveTargets | str, open_enum_validator(XAmzTargetRemoveTargets)
]
