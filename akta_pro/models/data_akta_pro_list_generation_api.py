from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAktaProListGenerationApi(SdkBaseModel):
    filters: Optional[dict[str, Any]] = UNSET
    """Structured filters object equivalent to the input query, using dotted-path filter keys."""


class DataAktaProListGenerationApiDict(TypedDict):
    filters: NotRequired[dict[str, Any]]
