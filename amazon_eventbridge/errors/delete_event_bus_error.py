from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteEventBusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteEventBusError:
    def map(self, status_code: int, content: bytes) -> DeleteEventBusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_event_bus_error_mapper: Final[ErrorMapper[DeleteEventBusErrorBody]] = _DeleteEventBusError()
