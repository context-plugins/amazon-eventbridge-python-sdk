from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListReplaysErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListReplaysError:
    def map(self, status_code: int, content: bytes) -> ListReplaysErrorBody:
        match status_code:
            case 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_replays_error_mapper: Final[ErrorMapper[ListReplaysErrorBody]] = _ListReplaysError()
