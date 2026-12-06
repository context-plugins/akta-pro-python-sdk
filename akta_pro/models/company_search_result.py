from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.company_status import CompanyStatusOrStr


class CompanySearchResult(SdkBaseModel):
    uuid: Optional[str] = UNSET
    """Unique Akta identifier for the company."""

    name: Optional[str] = UNSET
    """Legal or registered company name."""

    website: Optional[str] = UNSET
    """Primary website URL."""

    product_category: Optional[str] = UNSET
    """Primary product or service category."""

    company_status: Optional[CompanyStatusOrStr] = UNSET
    """Public market status."""


class CompanySearchResultDict(TypedDict):
    uuid: NotRequired[str]
    name: NotRequired[str]
    website: NotRequired[str]
    product_category: NotRequired[str]
    company_status: NotRequired[CompanyStatusOrStr]
