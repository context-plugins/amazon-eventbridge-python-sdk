from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEventBridgeRulesApi(str, Enum):
    AWS_EVENTS_DELETE_RULE = "AWSEvents.DeleteRule"

    __str__ = str.__str__


XAmzTargetAmazonEventBridgeRulesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEventBridgeRulesApi | str, open_enum_validator(XAmzTargetAmazonEventBridgeRulesApi)
]
