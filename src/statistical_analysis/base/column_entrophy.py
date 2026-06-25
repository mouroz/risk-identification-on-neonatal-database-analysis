import pandas as pd
import numpy as np

from typing import List
from scipy.stats import entropy


def normalized_entropy(col: pd.Series) -> float:
    """Compute normalized entropy of a categorical pandas Series."""
    value_counts = col.value_counts(normalize=True)
    h = entropy(value_counts, base=2)
    max_entropy = np.log2(len(value_counts))
    return h / max_entropy if max_entropy > 0 else 0.0


def get_entropy(df: pd.DataFrame, target_columns: List[str]) -> List[str]:
    """Return column names whose entropy is below the given threshold."""
    cols = []
    for col in target_columns:
        if col in df.columns:
            col_entropy = normalized_entropy(df[col])
            print(f'{col}, {col_entropy}, \n({df[col].value_counts(normalize=True)}) \n')
            cols.append((col, col_entropy))
                
    return cols

def find_low_entropy(df: pd.DataFrame, threshold: float = 0.5) -> List[str]:
    """Return column names whose entropy is  below the given threshold."""
    cols:List[str] = []
    print('###########################')
    print('COLUMNS WITH LOW ENTROPY')
    for col in df.columns:
        # MAKE SURE RENAME VALUES ARE NOT REPEATED!!
        # print(df.columns[df.columns == col])
        # print(df.columns.value_counts().loc[lambda x: x > 1])

        col_entropy = normalized_entropy(df[col])
        
        if col_entropy < threshold:
            print(f'{col}, {col_entropy}, \n({df[col].value_counts(normalize=True)}) \n')
            cols.append(col)
    
    print('###########################')
    return cols