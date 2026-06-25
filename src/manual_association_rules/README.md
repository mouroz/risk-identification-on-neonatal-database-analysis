# Purpose

Calculates association-rule metrics manually from a cleaned binary CSV dataset.

This module is used for focused analysis when the project needs to compare selected dataframe columns directly instead of using rules exported from Lattice Miner. It assumes binary columns where `X` represents a positive value and empty or missing values represent a negative value.

The main metrics calculated are:
- Count of rows where each column is positive
- Count of rows where both columns are positive
- Support
- Confidence in both directions
- Lift

# Code organization

The reusable library code lives in [base/](base/) and contains only pure functions — importing it has no side effects. The runnable example/usage code is isolated in [app.py](app.py), so it can be moved out of the module at any time without touching the library.

## Library (`base/`)

[base/manual_association.py](base/manual_association.py) contains the base calculation function:
- `calculate_string_binary_stats`: calculates counts, support, confidence and lift for two binary columns

[base/cross_association.py](base/cross_association.py) compares all pairs inside one group of columns:
- `calculate_cross_rules`: calculates pairwise association stats for every two-column combination

[base/premise_vs_consequence.py](base/premise_vs_consequence.py) compares one group of premise columns against one group of consequence columns:
- `calculate_premise_vs_consequence`: calculates stats for every premise/consequence pair
- `build_consequence_lift_table`: builds a table of confidence and lift values
- `build_suport_stats`: calculates support summary statistics by consequence
- `build_consequence_lift_table_w_support`: builds the main table and appends support, confidence and lift summaries

## Examples (`app.py`)

[app.py](app.py) holds the example implementations wired to specific dataset columns and output files. Each example is a function (`main_manual`, `main_cross`, `pre_con_main`) and none of them run on import. Run one explicitly with:

```
python -m src.manual_association_rules.app <manual|cross|premise>
```

# Notes

The examples in `app.py` currently use static file names such as `cleaned.csv`, `cross.txt`, `fine-iurg.txt` and `consequence_vs_premise_table.csv`. These are example-only concerns; the library functions in `base/` take their inputs as arguments and never touch the filesystem.
