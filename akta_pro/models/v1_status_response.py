from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .status_response import StatusResponse, StatusResponseDict


class V1StatusResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    data: Optional[StatusResponse] = UNSET
    credits_consumed: Optional[float] = UNSET


class V1StatusResponseDict(TypedDict):
    status: NotRequired[str]
    data: NotRequired[StatusResponseDict]
    credits_consumed: NotRequired[float]
