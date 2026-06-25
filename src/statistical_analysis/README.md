# Purpose

Provides small statistical analysis helpers used to inspect raw and preprocessed dataframes.

The module focuses on descriptive checks that help understand the dataset before and after preprocessing, such as:
- Value distributions by column
- Binary value distributions
- Normalized entropy for categorical columns
- Counts of rows where selected columns share the same value

These reports are mainly used as supporting analysis for validating preprocessing choices and understanding the resulting dataset.

# Code organization

Reusable code that is not implementation-specific sits inside [base](base/README.md).

[app.py](app.py) is a small command-line entry point for generating a distribution report from a CSV file.

Other methods are implementation specific:

-----

[bayles_count.py](bayles_count.py) contains Bayley domain-specific analysis code.


# Usage

Example:

```bash
python3 -m src.statistical_analysis.app data/table.csv
```
