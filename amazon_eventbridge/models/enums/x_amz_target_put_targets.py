from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutTargets(str, Enum):
    AWS_EVENTS_PUT_TARGETS = "AWSEvents.PutTargets"

    __str__ = str.__str__


XAmzTargetPutTargetsOrStr: TypeAlias = Annotated[XAmzTargetPutTargets | str, open_enum_validator(XAmzTargetPutTargets)]
