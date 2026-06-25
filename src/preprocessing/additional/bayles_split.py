from typing import List, Optional, Dict
from enum import Enum, auto
from dataclasses import dataclass
import itertools

from src.preprocessing.base.columns import *
from src.preprocessing.base.constants import *

## SPREADS DATAFRAMES INTO ONE FOR EACH BAYLES CONDITION



class BaylesPostFrameSplit(Enum):
    LANGUAGE = ColumnNames.LANGUAGE_DOMAIN_ABNORMAL.value.label
    PERCEPTUAL = ColumnNames.PERCEPTUAL_DOMAIN_ABNORMAL.value.label
    FINE = ColumnNames.FINE_MOTOR_ABNORMAL.value.label
    COGNITIVE = ColumnNames.COGNITIVE_DOMAIN_ABNORMAL.value.label
    COARSE = ColumnNames.COARSE_MOTOR_ABNORMAL.value.label
    
    @classmethod
    def all(cls) -> list[str]:
        return [member.value for member in cls]
    
    @classmethod
    def split_true(cls, df: pd.DataFrame) -> dict[str, pd.DataFrame]:
        """Return a dict of DataFrames filtered where each enum column is True."""
        enum_cols = [member.value for member in cls]

        result:dict[str, pd.DataFrame] = {}
        for member in cls:
            drop_cols = [col for col in enum_cols]
            
            frame = df[df[member.value] == YES].drop(columns=drop_cols).copy()
            result[member.name] = frame
            
        return result
        
    @classmethod
    def split_and_keep_true(cls, df: pd.DataFrame) -> dict[str, pd.DataFrame]:
        """Return a dict of DataFrames filtered where each enum column is True,
        dropping all enum columns from each resulting DataFrame."""
        
        enum_cols = [member.value for member in cls]

        result:dict[str, pd.DataFrame] = {}
        for member in cls:
            keep_col = member.value
            drop_cols = [col for col in enum_cols if col != keep_col]
            
            frame = df[df[keep_col] == YES].drop(columns=drop_cols).copy()
            
            # Move keep_col to the end
            cols = [col for col in frame.columns if col != keep_col] + [keep_col]
            frame = frame[cols]

            result[member.name] = frame

        return result