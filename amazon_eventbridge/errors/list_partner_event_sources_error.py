from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPartnerEventSourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPartnerEventSourcesError:
    def map(self, status_code: int, content: bytes) -> ListPartnerEventSourcesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_partner_event_sources_error_mapper: Final[
    ErrorMapper[ListPartnerEventSourcesErrorBody]
] = _ListPartnerEventSourcesError()
