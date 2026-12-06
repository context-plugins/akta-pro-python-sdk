from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Sentiment(str, Enum):
    """Article-level sentiment."""

    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

    __str__ = str.__str__


SentimentOrStr: TypeAlias = Annotated[Sentiment | str, open_enum_validator(Sentiment)]
