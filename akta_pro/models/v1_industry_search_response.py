from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .industry_search_result import IndustrySearchResult, IndustrySearchResultDict


class V1IndustrySearchResponse(SdkBaseModel):
    data: Optional[list[IndustrySearchResult]] = UNSET
    count: Optional[int] = UNSET
    """Number of industry objects returned in the data array."""

    credits_consumed: Optional[float] = UNSET


class V1IndustrySearchResponseDict(TypedDict):
    data: NotRequired[list[IndustrySearchResultDict]]
    count: NotRequired[int]
    credits_consumed: NotRequired[float]
