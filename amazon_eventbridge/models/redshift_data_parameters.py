from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RedshiftDataParameters(SdkBaseModel):
    secret_manager_arn: Optional[str] = Field(default=UNSET, alias="SecretManagerArn")
    """The name or ARN of the secret that enables access to the database. Required when authenticating using Amazon Web
    Services Secrets Manager."""

    database: str = Field(alias="Database")
    """The name of the database. Required when authenticating using temporary credentials."""

    db_user: Optional[str] = Field(default=UNSET, alias="DbUser")
    """The database user name. Required when authenticating using temporary credentials."""

    sql: Optional[str] = Field(default=UNSET, alias="Sql")
    """The SQL statement text to run."""

    statement_name: Optional[str] = Field(default=UNSET, alias="StatementName")
    """The name of the SQL statement. You can name the SQL statement when you create it to identify the query."""

    with_event: Optional[bool] = Field(default=UNSET, alias="WithEvent")
    """Indicates whether to send an event back to EventBridge after the SQL statement runs."""

    sqls: Optional[list[str]] = Field(default=UNSET, alias="Sqls")
    """One or more SQL statements to run. The SQL statements are run as a single transaction. They run serially in the
    order of the array. Subsequent SQL statements don't start until the previous statement in the array completes. If
    any SQL statement fails, then because they are run as one transaction, all work is rolled back."""


class RedshiftDataParametersDict(TypedDict):
    secret_manager_arn: NotRequired[str]
    database: str
    db_user: NotRequired[str]
    sql: NotRequired[str]
    statement_name: NotRequired[str]
    with_event: NotRequired[bool]
    sqls: NotRequired[list[str]]
