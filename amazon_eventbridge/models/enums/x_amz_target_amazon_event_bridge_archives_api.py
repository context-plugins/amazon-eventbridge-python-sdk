from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeArchivesApi(str, Enum):
    AWS_EVENTS_CREATE_ARCHIVE = "AWSEvents.CreateArchive"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeArchivesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeArchivesApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeArchivesApi)
]
