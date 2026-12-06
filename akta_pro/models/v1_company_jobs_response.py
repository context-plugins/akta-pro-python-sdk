from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1CompanyJobsResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    data: Optional[list[dict[str, Any]]] = UNSET
    count: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyJobsResponseDict(TypedDict):
    status: NotRequired[str]
    data: NotRequired[list[dict[str, Any]]]
    count: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
    credits_consumed: NotRequired[float]
