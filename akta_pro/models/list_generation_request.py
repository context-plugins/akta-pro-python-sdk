from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.sort_by import SortByOrStr
from .enums.sort_order import SortOrderOrStr


class ListGenerationRequest(SdkBaseModel):
    query: Optional[str] = UNSET
    """Natural language search query (e.g. 'SaaS companies in the US with Series A funding'). Cannot be used with
    filters."""

    filters: Optional[dict[str, Any]] = UNSET
    """Structured filter conditions. Use the Filter Builder API to generate valid filters. Cannot be used with query.
    See filter options at /api-reference/listgen-api."""

    sections: Optional[list[str]] = UNSET
    """Data enrichment sections to include. Values: firmographic, business_model, company_assessment, trust_signal,
    company_hierarchy, digital_presence, financial_estimate, location, management_profile, product_offering,
    strategic_signal, customer_profile, industry, technology, funding_detail (Subscription, Enterprise),
    mna_and_investment (Subscription, Enterprise)"""

    sort_by: Optional[SortByOrStr] = UNSET
    """Field to sort results by. Default: relevance"""

    sort_order: Optional[SortOrderOrStr] = UNSET
    """Sort direction. Default: desc"""

    limit: Optional[int] = UNSET
    """Maximum companies to return. Default: 50, Max: 500"""

    offset: Optional[int] = UNSET
    """Number of results to skip for pagination. Default: 0"""


class ListGenerationRequestDict(TypedDict):
    query: NotRequired[str]
    filters: NotRequired[dict[str, Any]]
    sections: NotRequired[list[str]]
    sort_by: NotRequired[SortByOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    limit: NotRequired[int]
    offset: NotRequired[int]
