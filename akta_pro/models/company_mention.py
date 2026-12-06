from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompanyMention(SdkBaseModel):
    company_id: Optional[UUID] = UNSET
    """Akta UUID for the company."""

    name: Optional[str] = UNSET
    """Company display name."""

    website: Optional[str] = UNSET
    """Company website URL."""

    is_primary: Optional[bool] = UNSET
    """True if this is the main company the article is about."""


class CompanyMentionDict(TypedDict):
    company_id: NotRequired[UUID]
    name: NotRequired[str]
    website: NotRequired[str]
    is_primary: NotRequired[bool]
