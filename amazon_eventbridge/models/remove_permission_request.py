from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RemovePermissionRequest(SdkBaseModel):
    statement_id: Optional[str] = Field(default=UNSET, alias="StatementId")
    """The statement ID corresponding to the account that is no longer allowed to put events to the default event
    bus."""

    remove_all_permissions: Optional[bool] = Field(default=UNSET, alias="RemoveAllPermissions")
    """Specifies whether to remove all permissions."""

    event_bus_name: Optional[str] = Field(default=UNSET, alias="EventBusName")
    """The name of the event bus to revoke permissions for. If you omit this, the default event bus is used."""


class RemovePermissionRequestDict(TypedDict):
    statement_id: NotRequired[str]
    remove_all_permissions: NotRequired[bool]
    event_bus_name: NotRequired[str]
