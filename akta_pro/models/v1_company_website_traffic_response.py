from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_v1_company_website_traffic_response import (
    DataV1CompanyWebsiteTrafficResponse,
    DataV1CompanyWebsiteTrafficResponseDict,
)


class V1CompanyWebsiteTrafficResponse(SdkBaseModel):
    data: Optional[DataV1CompanyWebsiteTrafficResponse] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyWebsiteTrafficResponseDict(TypedDict):
    data: NotRequired[DataV1CompanyWebsiteTrafficResponseDict]
    credits_consumed: NotRequired[float]
