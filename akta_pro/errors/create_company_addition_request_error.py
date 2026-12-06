from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCompanyAdditionRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCompanyAdditionRequestError:
    def map(self, status_code: int, content: bytes) -> CreateCompanyAdditionRequestErrorBody:
        match status_code:
            case 400 | 401:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_company_addition_request_error_mapper: Final[
    ErrorMapper[CreateCompanyAdditionRequestErrorBody]
] = _CreateCompanyAdditionRequestError()
