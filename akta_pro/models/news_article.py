from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .company_mention import CompanyMention, CompanyMentionDict
from .enums.sentiment import SentimentOrStr
from .industry import Industry, IndustryDict
from .tag_model import TagModel, TagModelDict


class NewsArticle(SdkBaseModel):
    title: Optional[str] = UNSET
    """Headline of the article."""

    url: Optional[str] = UNSET
    """Canonical URL of the original article."""

    publisher: Optional[str] = UNSET
    """Name of the publishing outlet."""

    published_date: Optional[str] = UNSET
    """Publication date in YYYY-MM-DD format."""

    sentiment: Optional[SentimentOrStr] = UNSET
    """Article-level sentiment."""

    news_score: Optional[float] = UNSET
    """Relevance and quality score between 0.0 and 1.0."""

    ai_summary: Optional[str] = UNSET
    """AI-generated summary of the article."""

    full_text: Optional[str] = UNSET
    """Complete body text of the article."""

    original_language: Optional[str] = UNSET
    """ISO 639-1 language code."""

    author: Optional[str] = UNSET
    """Article author name."""

    countries: Optional[list[str]] = UNSET
    """Array of ISO 3166-1 alpha-2 country codes."""

    industries: Optional[list[Industry]] = UNSET
    """Industries associated with the article."""

    types: Optional[list[TagModel]] = UNSET
    """News types associated with the article."""

    company_mentions: Optional[list[CompanyMention]] = UNSET
    """Companies mentioned in the article."""


class NewsArticleDict(TypedDict):
    title: NotRequired[str]
    url: NotRequired[str]
    publisher: NotRequired[str]
    published_date: NotRequired[str]
    sentiment: NotRequired[SentimentOrStr]
    news_score: NotRequired[float]
    ai_summary: NotRequired[str]
    full_text: NotRequired[str]
    original_language: NotRequired[str]
    author: NotRequired[str]
    countries: NotRequired[list[str]]
    industries: NotRequired[list[IndustryDict]]
    types: NotRequired[list[TagModelDict]]
    company_mentions: NotRequired[list[CompanyMentionDict]]
