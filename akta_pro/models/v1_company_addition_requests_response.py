from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .company_addition_response import CompanyAdditionResponse, CompanyAdditionResponseDict


class V1CompanyAdditionRequestsResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    data: Optional[CompanyAdditionResponse] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyAdditionRequestsResponseDict(TypedDict):
    status: NotRequired[str]
    data: NotRequired[CompanyAdditionResponseDict]
    credits_consumed: NotRequired[float]
