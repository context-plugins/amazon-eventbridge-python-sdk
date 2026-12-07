from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .connection_auth_response_parameters import ConnectionAuthResponseParameters, ConnectionAuthResponseParametersDict
from .describe_connection_connectivity_parameters import (
    DescribeConnectionConnectivityParameters,
    DescribeConnectionConnectivityParametersDict,
)
from .enums.authorization_type_describe_connection_response import AuthorizationTypeDescribeConnectionResponseOrStr
from .enums.connection_state_describe_connection_response import ConnectionStateDescribeConnectionResponseOrStr


class DescribeConnectionResponse(SdkBaseModel):
    connection_arn: Optional[str] = Field(default=UNSET, alias="ConnectionArn")
    """The ARN of the connection retrieved."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the connection retrieved."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the connection retrieved."""

    invocation_connectivity_parameters: Optional[DescribeConnectionConnectivityParameters] = Field(
        default=UNSET, alias="InvocationConnectivityParameters"
    )
    connection_state: Optional[ConnectionStateDescribeConnectionResponseOrStr] = Field(
        default=UNSET, alias="ConnectionState"
    )
    """The state of the connection retrieved."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason that the connection is in the current connection state."""

    authorization_type: Optional[AuthorizationTypeDescribeConnectionResponseOrStr] = Field(
        default=UNSET, alias="AuthorizationType"
    )
    """The type of authorization specified for the connection."""

    secret_arn: Optional[str] = Field(default=UNSET, alias="SecretArn")
    """The ARN of the secret created from the authorization parameters specified for the connection."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use to encrypt the connection, if one has been
    specified. For more information, see Encrypting connections in the Amazon EventBridge User Guide."""

    auth_parameters: Optional[ConnectionAuthResponseParameters] = Field(default=UNSET, alias="AuthParameters")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """A time stamp for the time that the connection was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """A time stamp for the time that the connection was last modified."""

    last_authorized_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthorizedTime")
    """A time stamp for the time that the connection was last authorized."""


class DescribeConnectionResponseDict(TypedDict):
    connection_arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    invocation_connectivity_parameters: NotRequired[DescribeConnectionConnectivityParametersDict]
    connection_state: NotRequired[ConnectionStateDescribeConnectionResponseOrStr]
    state_reason: NotRequired[str]
    authorization_type: NotRequired[AuthorizationTypeDescribeConnectionResponseOrStr]
    secret_arn: NotRequired[str]
    kms_key_identifier: NotRequired[str]
    auth_parameters: NotRequired[ConnectionAuthResponseParametersDict]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    last_authorized_time: NotRequired[RFC3339DateTime]
