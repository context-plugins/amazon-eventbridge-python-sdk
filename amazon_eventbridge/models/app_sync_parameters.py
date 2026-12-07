from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppSyncParameters(SdkBaseModel):
    graph_ql_operation: Optional[str] = Field(default=UNSET, alias="GraphQLOperation")
    """The GraphQL operation; that is, the query, mutation, or subscription to be parsed and executed by the GraphQL
    service. For more information, see Operations in the AppSync User Guide."""


class AppSyncParametersDict(TypedDict):
    graph_ql_operation: NotRequired[str]
