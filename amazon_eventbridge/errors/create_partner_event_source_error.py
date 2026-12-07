from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePartnerEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePartnerEventSourceError:
    def map(self, status_code: int, content: bytes) -> CreatePartnerEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_partner_event_source_error_mapper: Final[
    ErrorMapper[CreatePartnerEventSourceErrorBody]
] = _CreatePartnerEventSourceError()
