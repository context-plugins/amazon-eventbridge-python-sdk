from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connectivity_resource_parameters import ConnectivityResourceParameters, ConnectivityResourceParametersDict
from .enums.authorization_type_update_connection_request import AuthorizationTypeUpdateConnectionRequestOrStr
from .update_connection_auth_request_parameters import (
    UpdateConnectionAuthRequestParameters,
    UpdateConnectionAuthRequestParametersDict,
)


class UpdateConnectionRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the connection to update."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the connection."""

    authorization_type: Optional[AuthorizationTypeUpdateConnectionRequestOrStr] = Field(
        default=UNSET, alias="AuthorizationType"
    )
    """The type of authorization to use for the connection."""

    auth_parameters: Optional[UpdateConnectionAuthRequestParameters] = Field(default=UNSET, alias="AuthParameters")
    invocation_connectivity_parameters: Optional[ConnectivityResourceParameters] = Field(
        default=UNSET, alias="InvocationConnectivityParameters"
    )
    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt this connection. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key
    alias ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned
    key to encrypt the connection. For more information, see Identify and view keys in the Key Management Service
    Developer Guide."""


class UpdateConnectionRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    authorization_type: NotRequired[AuthorizationTypeUpdateConnectionRequestOrStr]
    auth_parameters: NotRequired[UpdateConnectionAuthRequestParametersDict]
    invocation_connectivity_parameters: NotRequired[ConnectivityResourceParametersDict]
    kms_key_identifier: NotRequired[str]
