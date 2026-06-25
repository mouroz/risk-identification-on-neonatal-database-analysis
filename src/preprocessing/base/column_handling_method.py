from typing import List
from enum import Enum, auto

from src.preprocessing.base.constants import *

# Defines simple handling methods on column initialization
# Allows for simple standardized handling of columns
# Additional labels like OTHER and SPLIT can be used for more complex handling

class HandlingMethod(Enum):
    # Binary columns with yes / no fields. 
    # The yes field is first value after BINARY
    # The other field is the no value
    BINARY_1_0 = auto()
    BINARY_0_1 = auto()
    BINARY_1_2 = auto()
    BINARY_2_1 = auto()
    CONTINUOUS_0_REMAINDER = auto()

    # DROP
    IGNORE = auto()
    OTHER = auto()
    SPLIT = auto()
    
    @classmethod 
    def all(cls) -> List[str]:
        return [member.name for member in cls]

