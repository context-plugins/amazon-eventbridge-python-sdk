from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPartnerEventSourceAccounts(str, Enum):
    AWS_EVENTS_LIST_PARTNER_EVENT_SOURCE_ACCOUNTS = "AWSEvents.ListPartnerEventSourceAccounts"

    __str__ = str.__str__


XAmzTargetListPartnerEventSourceAccountsOrStr: TypeAlias = Annotated[
    XAmzTargetListPartnerEventSourceAccounts | str, open_enum_validator(XAmzTargetListPartnerEventSourceAccounts)
]
