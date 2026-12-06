from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetWebsiteTrafficErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetWebsiteTrafficError:
    def map(self, status_code: int, content: bytes) -> GetWebsiteTrafficErrorBody:
        match status_code:
            case 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_website_traffic_error_mapper: Final[ErrorMapper[GetWebsiteTrafficErrorBody]] = _GetWebsiteTrafficError()
