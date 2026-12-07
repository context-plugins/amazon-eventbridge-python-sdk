from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApiDestinationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApiDestinationsError:
    def map(self, status_code: int, content: bytes) -> ListApiDestinationsErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_api_destinations_error_mapper: Final[ErrorMapper[ListApiDestinationsErrorBody]] = _ListApiDestinationsError()
