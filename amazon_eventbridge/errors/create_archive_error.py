from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateArchiveErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateArchiveError:
    def map(self, status_code: int, content: bytes) -> CreateArchiveErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_archive_error_mapper: Final[ErrorMapper[CreateArchiveErrorBody]] = _CreateArchiveError()
