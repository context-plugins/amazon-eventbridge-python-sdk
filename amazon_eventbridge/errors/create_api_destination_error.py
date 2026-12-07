from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateApiDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateApiDestinationError:
    def map(self, status_code: int, content: bytes) -> CreateApiDestinationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_api_destination_error_mapper: Final[ErrorMapper[CreateApiDestinationErrorBody]] = _CreateApiDestinationError()
