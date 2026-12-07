from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEventSources(str, Enum):
    AWS_EVENTS_LIST_EVENT_SOURCES = "AWSEvents.ListEventSources"

    __str__ = str.__str__


XAmzTargetListEventSourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListEventSources | str, open_enum_validator(XAmzTargetListEventSources)
]
