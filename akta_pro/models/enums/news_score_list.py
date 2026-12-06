from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewsScoreList(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    ALL = "all"

    __str__ = str.__str__


NewsScoreListOrStr: TypeAlias = Annotated[NewsScoreList | str, open_enum_validator(NewsScoreList)]
