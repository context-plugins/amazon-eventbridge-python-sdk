from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListArchivesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListArchivesError:
    def map(self, status_code: int, content: bytes) -> ListArchivesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_archives_error_mapper: Final[ErrorMapper[ListArchivesErrorBody]] = _ListArchivesError()
