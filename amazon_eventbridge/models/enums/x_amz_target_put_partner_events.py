from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutPartnerEvents(str, Enum):
    AWS_EVENTS_PUT_PARTNER_EVENTS = "AWSEvents.PutPartnerEvents"

    __str__ = str.__str__


XAmzTargetPutPartnerEventsOrStr: TypeAlias = Annotated[
    XAmzTargetPutPartnerEvents | str, open_enum_validator(XAmzTargetPutPartnerEvents)
]
