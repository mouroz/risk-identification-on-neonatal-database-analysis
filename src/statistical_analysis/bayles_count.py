import pandas as pd
import logging

from typing import Dict


from src.preprocessing.base.columns import ColumnNames
import src.statistical_analysis.base.column_distribution as ca


def get_bayles_count(df: pd.DataFrame, output:str):
    
    # Set up logging
    logging.basicConfig(
        filename=output,   # Log file name
        filemode='w',  # Overwrite the log file on each run
        level=logging.INFO,            # Log level
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    
    count_dict:Dict[str, pd.Series[int]] = ca.get_columns_uniques_counts(df)
    logging.info("Column value counts: %s", count_dict)
        
    columns = [
        ColumnNames.LANGUAGE_DOMAIN_ABNORMAL.value.label,
        ColumnNames.PERCEPTUAL_DOMAIN_ABNORMAL.value.label,
        ColumnNames.FINE_MOTOR_ABNORMAL.value.label,
        ColumnNames.COGNITIVE_DOMAIN_ABNORMAL.value.label,
        ColumnNames.COARSE_MOTOR_ABNORMAL.value.label,
    ]
    
    result = ca.rows_with_equal_value_count(df, columns)
    
    logging.info("Count of YES vs Partial: %s", result)
    