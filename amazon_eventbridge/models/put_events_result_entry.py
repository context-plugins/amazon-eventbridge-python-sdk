from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutEventsResultEntry(SdkBaseModel):
    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The ID of the event."""

    error_code: Optional[str] = Field(default=UNSET, alias="ErrorCode")
    """The error code that indicates why the event submission failed. Retryable errors include: InternalFailure The
    request processing has failed because of an unknown error, exception or failure. ThrottlingException The request was
    denied due to request throttling. Non-retryable errors include: AccessDeniedException You do not have sufficient
    access to perform this action. InvalidAccountIdException The account ID provided is not valid. InvalidArgument A
    specified parameter is not valid. MalformedDetail The JSON provided is not valid. RedactionFailure Redacting the
    CloudTrail event failed. NotAuthori"""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message that explains why the event submission failed."""


class PutEventsResultEntryDict(TypedDict):
    event_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
