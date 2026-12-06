from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListGenerationResponse(SdkBaseModel):
    data: Optional[list[dict[str, Any]]] = UNSET
    count: Optional[int] = UNSET
    """Number of companies returned."""

    total_count: Optional[int] = UNSET
    """Total matching companies. Capped at 500."""

    credits_consumed: Optional[float] = UNSET
    """Credits consumed. Returns 0 when no enrichment sections requested."""


class ListGenerationResponseDict(TypedDict):
    data: NotRequired[list[dict[str, Any]]]
    count: NotRequired[int]
    total_count: NotRequired[int]
    credits_consumed: NotRequired[float]
