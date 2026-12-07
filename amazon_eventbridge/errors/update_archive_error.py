from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateArchiveErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateArchiveError:
    def map(self, status_code: int, content: bytes) -> UpdateArchiveErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_archive_error_mapper: Final[ErrorMapper[UpdateArchiveErrorBody]] = _UpdateArchiveError()
