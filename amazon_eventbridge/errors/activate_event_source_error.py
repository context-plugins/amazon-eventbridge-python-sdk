from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivateEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivateEventSourceError:
    def map(self, status_code: int, content: bytes) -> ActivateEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_event_source_error_mapper: Final[ErrorMapper[ActivateEventSourceErrorBody]] = _ActivateEventSourceError()
