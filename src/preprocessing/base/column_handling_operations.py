import pandas as pd


from src.preprocessing.base.columns import ColumnNames
from src.preprocessing.base.column_handling_method import HandlingMethod
from src.preprocessing.base.constants import *


def nominal_replacements(df: pd.DataFrame):
    cols = ColumnNames.label_by_handling_method(HandlingMethod.BINARY_0_1)
    df[cols] = df[cols].replace({0: YES, 1: NO})
    
    cols = ColumnNames.label_by_handling_method(HandlingMethod.BINARY_1_0)
    df[cols] = df[cols].replace({0: NO, 1: YES})
    
    cols = ColumnNames.label_by_handling_method(HandlingMethod.BINARY_1_2)
    df[cols] = df[cols].replace({1: YES, 2: NO})
    
    cols = ColumnNames.label_by_handling_method(HandlingMethod.BINARY_2_1)
    df[cols] = df[cols].replace({1: NO, 2: YES})

    cols = ColumnNames.label_by_handling_method(HandlingMethod.CONTINUOUS_0_REMAINDER)
    df[cols] = df[cols].applymap(lambda x: YES if x == 0 else NO)
    