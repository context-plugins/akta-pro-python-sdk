from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data import Data, DataDict


class V1CompanyHeadcountTrendsResponse(SdkBaseModel):
    data: Optional[Data] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1CompanyHeadcountTrendsResponseDict(TypedDict):
    data: NotRequired[DataDict]
    credits_consumed: NotRequired[float]
