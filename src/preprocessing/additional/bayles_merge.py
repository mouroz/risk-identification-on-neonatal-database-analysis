from typing import List, Tuple, TypeAlias, Dict
from enum import Enum, auto
from dataclasses import dataclass
import itertools

from src.preprocessing.base.columns import *
from src.preprocessing.base.constants import *


## MERGES BAYLES COLUMNS INTO A SINGLE COLUMN ON SAME DATAFRAME AS ABNORMAL_DEVELOPMENT


FrameMergeValue: TypeAlias = Tuple[str, List[str]]

class BaylesMerge(Enum):
    ABNORMAL_DEVELOPMENT: FrameMergeValue = (
        "Bayles_abnormal",  # target column name
        [
            ColumnNames.FINE_MOTOR_ABNORMAL.value.label,
            ColumnNames.COARSE_MOTOR_ABNORMAL.value.label,
            ColumnNames.LANGUAGE_DOMAIN_ABNORMAL.value.label,
            ColumnNames.COGNITIVE_DOMAIN_ABNORMAL.value.label,
            ColumnNames.PERCEPTUAL_DOMAIN_ABNORMAL.value.label,
        ]
    )
    
    @property
    def column_name(self) -> str:
        return self.value[0]

    @property
    def source_columns(self) -> List[str]:
        return self.value[1]


    
    @classmethod
    def all(cls) -> list["BaylesMerge"]:
        return list(cls)
    
    
    @classmethod
    def all_lists(cls) -> list[list[str]]:
        return [member.value for member in cls]
    
    
    @staticmethod
    def merge_columns(df: pd.DataFrame, exclude:bool = True):
        groups: list[BaylesMerge] = BaylesMerge.all()

        for i, group in enumerate(groups):
            # Create a boolean mask where YES is True
            mask = df[group.source_columns] == YES
            
            # Row-wise OR (if any column in group is YES)
            merged_series = mask.any(axis=1).map(lambda x: YES if x else NO)
            df[group.column_name] = merged_series
            
            missing = [col for col in group.source_columns if col not in df.columns]
            if missing:
                print(f"Warning: Missing columns in drop: {missing}")

            if exclude:
                df.drop(group.source_columns, axis=1, inplace=True)
                
