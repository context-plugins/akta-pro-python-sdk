from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReviewQuestionAnswer(SdkBaseModel):
    question: Optional[str] = UNSET
    answer: Optional[str] = UNSET


class ReviewQuestionAnswerDict(TypedDict):
    question: NotRequired[str]
    answer: NotRequired[str]
