# Purpose

Base functions usable by other modules in the [src](../../README.md) folder.

# Code organization

[column_distribution.py](column_distribution.py) contains distribution report helpers. It can:
- Count unique values for selected columns
- Generate a text report showing the most frequent values in every dataframe column
- Generate a binary distribution report for dataframes where `X` represents a positive value and an empty string represents a negative value
- Load a CSV file and generate a distribution report from it

[column_entrophy.py](column_entrophy.py) contains entropy helpers for categorical columns. It includes:
- `normalized_entropy`: computes normalized entropy for a pandas Series
- `get_entropy`: computes entropy for selected columns
- `find_low_entropy`: lists columns whose entropy is below a threshold

[rows_with_equal_values.py](rows_with_equal_values.py) contains helpers for counting rows where a group of columns all have a selected value.
