from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTestEventPattern(str, Enum):
    AWS_EVENTS_TEST_EVENT_PATTERN = "AWSEvents.TestEventPattern"

    __str__ = str.__str__


XAmzTargetTestEventPatternOrStr: TypeAlias = Annotated[
    XAmzTargetTestEventPattern | str, open_enum_validator(XAmzTargetTestEventPattern)
]
