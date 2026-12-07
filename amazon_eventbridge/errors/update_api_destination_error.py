from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApiDestinationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApiDestinationError:
    def map(self, status_code: int, content: bytes) -> UpdateApiDestinationErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_api_destination_error_mapper: Final[ErrorMapper[UpdateApiDestinationErrorBody]] = _UpdateApiDestinationError()
