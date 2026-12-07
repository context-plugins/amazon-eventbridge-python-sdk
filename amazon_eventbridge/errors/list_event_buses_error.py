from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEventBusesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEventBusesError:
    def map(self, status_code: int, content: bytes) -> ListEventBusesErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_event_buses_error_mapper: Final[ErrorMapper[ListEventBusesErrorBody]] = _ListEventBusesError()
