from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPartnerEventSources(str, Enum):
    AWS_EVENTS_LIST_PARTNER_EVENT_SOURCES = "AWSEvents.ListPartnerEventSources"

    __str__ = str.__str__


XAmzTargetListPartnerEventSourcesOrStr: TypeAlias = Annotated[
    XAmzTargetListPartnerEventSources | str, open_enum_validator(XAmzTargetListPartnerEventSources)
]
