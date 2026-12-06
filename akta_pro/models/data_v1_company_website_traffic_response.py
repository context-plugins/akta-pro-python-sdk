from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataV1CompanyWebsiteTrafficResponse(SdkBaseModel):
    uuid: Optional[str] = UNSET
    engagements: Optional[dict[str, Any]] = UNSET
    estimated_monthly_visits: Optional[dict[str, Any]] = UNSET
    traffic_sources: Optional[dict[str, Any]] = UNSET


class DataV1CompanyWebsiteTrafficResponseDict(TypedDict):
    uuid: NotRequired[str]
    engagements: NotRequired[dict[str, Any]]
    estimated_monthly_visits: NotRequired[dict[str, Any]]
    traffic_sources: NotRequired[dict[str, Any]]
