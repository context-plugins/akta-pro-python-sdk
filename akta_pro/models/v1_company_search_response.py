from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .company_search_result import CompanySearchResult, CompanySearchResultDict


class V1CompanySearchResponse(SdkBaseModel):
    data: Optional[list[CompanySearchResult]] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanySearchResponseDict(TypedDict):
    data: NotRequired[list[CompanySearchResultDict]]
    credits_consumed: NotRequired[float]
