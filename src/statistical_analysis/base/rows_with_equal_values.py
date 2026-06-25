import pandas as pd




def rows_with_equal_value(df: pd.DataFrame, columns: list[str], true_value: str) -> pd.Series[bool]:
    """
    Given a DataFrame and a list of column names, return the count of rows where:
    - all listed columns contain the assigned true value
    - 

    Returns a dictionary with keys:
    - 'all_yes': number of rows where all columns are YES
    - 'not_all_yes': number of rows where at least one column is not YES
    """
    # Boolean mask: True where all specified columns are YES
    return (df[columns] == true_value).all(axis=1)


def rows_with_equal_value_count(df: pd.DataFrame, columns: list[str], true_value: str) -> int:
    series = rows_with_equal_value(df, columns, true_value)
    return series.sum()