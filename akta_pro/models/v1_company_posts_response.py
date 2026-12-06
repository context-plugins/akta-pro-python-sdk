from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class V1CompanyPostsResponse(SdkBaseModel):
    data: Optional[dict[str, Any]] = UNSET
    count: Optional[int] = UNSET
    limit: Optional[int] = UNSET
    offset: Optional[int] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyPostsResponseDict(TypedDict):
    data: NotRequired[dict[str, Any]]
    count: NotRequired[int]
    limit: NotRequired[int]
    offset: NotRequired[int]
    credits_consumed: NotRequired[float]
