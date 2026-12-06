from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_akta_pro_list_generation_api import DataAktaProListGenerationApi, DataAktaProListGenerationApiDict


class TranslateQueryResponse(SdkBaseModel):
    data: Optional[DataAktaProListGenerationApi] = UNSET
    credits_consumed: Optional[float] = UNSET


class TranslateQueryResponseDict(TypedDict):
    data: NotRequired[DataAktaProListGenerationApiDict]
    credits_consumed: NotRequired[float]
