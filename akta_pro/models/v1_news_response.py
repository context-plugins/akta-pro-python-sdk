from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .news_article import NewsArticle, NewsArticleDict


class V1NewsResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    total: Optional[int] = UNSET
    """Total matching articles available."""

    count: Optional[int] = UNSET
    """Number of articles returned in the data array."""

    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    credits_consumed: Optional[float] = UNSET
    data: Optional[list[NewsArticle]] = UNSET


class V1NewsResponseDict(TypedDict):
    status: NotRequired[str]
    total: NotRequired[int]
    count: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
    credits_consumed: NotRequired[float]
    data: NotRequired[list[NewsArticleDict]]
