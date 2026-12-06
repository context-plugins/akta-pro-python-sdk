from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

IndustrySearchErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _IndustrySearchError:
    def map(self, status_code: int, content: bytes) -> IndustrySearchErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


industry_search_error_mapper: Final[ErrorMapper[IndustrySearchErrorBody]] = _IndustrySearchError()
