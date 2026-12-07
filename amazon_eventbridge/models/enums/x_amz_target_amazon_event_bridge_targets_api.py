from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeTargetsApi(str, Enum):
    AWS_EVENTS_LIST_TARGETS_BY_RULE = "AWSEvents.ListTargetsByRule"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeTargetsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeTargetsApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeTargetsApi)
]
