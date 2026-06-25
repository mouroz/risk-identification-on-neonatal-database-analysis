import pandas as pd



from src.preprocessing.base.columns import *
from src.preprocessing.base.column_handling_split import *
from src.preprocessing.base.column_handling_operations import *

import src.statistical_analysis.base.column_distribution as cd



def general_extract_pipeline(
    path, raw_distribution_report=None
):
    df = pd.read_csv(path, decimal=",", usecols=ColumnNames.all_src_names())  # Load CSV
    df.columns = df.columns.str.strip()
    ColumnNames.rename_columns(df)  # Rename columns to standard names
    
    # Analysis of raw csv with only renamed and filtered columns
    if raw_distribution_report is not None:
        cd.generate_distribution_report(df, raw_distribution_report)
    
    
    # Inplace replacements
    nominal_replacements(df)  # Replace nominal values with YES/NO
    ColumnsAfterSplit.split_all(df)  # Apply splits based on SplitNames
    
    return df


    
