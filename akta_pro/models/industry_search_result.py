from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndustrySearchResult(SdkBaseModel):
    code: Optional[str] = UNSET
    """Unique industry code."""

    industry_name: Optional[str] = UNSET
    """Full name of the industry."""

    similarity: Optional[float] = UNSET
    """Similarity score between the query and the matched industry, ranging from 0 to 1. Higher values indicate a closer
    match."""


class IndustrySearchResultDict(TypedDict):
    code: NotRequired[str]
    industry_name: NotRequired[str]
    similarity: NotRequired[float]
