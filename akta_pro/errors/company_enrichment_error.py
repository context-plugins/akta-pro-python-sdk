from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CompanyEnrichmentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CompanyEnrichmentError:
    def map(self, status_code: int, content: bytes) -> CompanyEnrichmentErrorBody:
        match status_code:
            case 400 | 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


company_enrichment_error_mapper: Final[ErrorMapper[CompanyEnrichmentErrorBody]] = _CompanyEnrichmentError()
