from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetNewsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetNewsError:
    def map(self, status_code: int, content: bytes) -> GetNewsErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_news_error_mapper: Final[ErrorMapper[GetNewsErrorBody]] = _GetNewsError()
