from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEventBus2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEventBus2Error:
    def map(self, status_code: int, content: bytes) -> CreateEventBus2ErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_event_bus2_error_mapper: Final[ErrorMapper[CreateEventBus2ErrorBody]] = _CreateEventBus2Error()
