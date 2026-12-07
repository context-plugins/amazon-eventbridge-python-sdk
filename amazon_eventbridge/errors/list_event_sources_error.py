from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEventSourcesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEventSourcesError:
    def map(self, status_code: int, content: bytes) -> ListEventSourcesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_event_sources_error_mapper: Final[ErrorMapper[ListEventSourcesErrorBody]] = _ListEventSourcesError()
