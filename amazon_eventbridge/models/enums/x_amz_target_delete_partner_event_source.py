from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePartnerEventSource(str, Enum):
    AWS_EVENTS_DELETE_PARTNER_EVENT_SOURCE = "AWSEvents.DeletePartnerEventSource"

    __str__ = str.__str__


XAmzTargetDeletePartnerEventSourceOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePartnerEventSource | str, open_enum_validator(XAmzTargetDeletePartnerEventSource)
]
