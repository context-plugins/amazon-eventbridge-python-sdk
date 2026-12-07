from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeactivateEventSourceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeactivateEventSourceError:
    def map(self, status_code: int, content: bytes) -> DeactivateEventSourceErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deactivate_event_source_error_mapper: Final[ErrorMapper[DeactivateEventSourceErrorBody]] = _DeactivateEventSourceError()
