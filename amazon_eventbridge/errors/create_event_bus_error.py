from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateEventBusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateEventBusError:
    def map(self, status_code: int, content: bytes) -> CreateEventBusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_event_bus_error_mapper: Final[ErrorMapper[CreateEventBusErrorBody]] = _CreateEventBusError()
