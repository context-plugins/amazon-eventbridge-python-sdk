from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteArchiveErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteArchiveError:
    def map(self, status_code: int, content: bytes) -> DeleteArchiveErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_archive_error_mapper: Final[ErrorMapper[DeleteArchiveErrorBody]] = _DeleteArchiveError()
