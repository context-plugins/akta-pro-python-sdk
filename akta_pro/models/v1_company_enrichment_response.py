from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1CompanyEnrichmentResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    data: Optional[dict[str, Any]] = UNSET
    """Enriched company data keyed by section name."""

    count: Optional[int] = UNSET
    """Number of sections returned."""

    credits_consumed: Optional[float] = UNSET


class V1CompanyEnrichmentResponseDict(TypedDict):
    status: NotRequired[str]
    data: NotRequired[dict[str, Any]]
    count: NotRequired[int]
    credits_consumed: NotRequired[float]
