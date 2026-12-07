from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePartnerEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePartnerEventSourceError:
    def map(self, status_code: int, content: bytes) -> DeletePartnerEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_partner_event_source_error_mapper: Final[
    ErrorMapper[DeletePartnerEventSourceErrorBody]
] = _DeletePartnerEventSourceError()
