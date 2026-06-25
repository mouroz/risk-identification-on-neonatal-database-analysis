# Purpose

General preprocessing baseline. Exposes a *general_extract_pipeline* method that extracts the database csv and does all the base preprocessing before exposing the panda  dataframe.

Preprocessing includes: 
- Renaming
- Changing binary columns initial values to the binary format used on the frame (defined by the YES and NO variables in [constants.py](constants.py))
- Splitting columns into multiple binary columns based on criteria
- Generating statistical reports over column data

# Code organization 

Pandas dataframes and numpy methods are used on many of the files to store and manipulate data.

Local paths are currently included on [../path.py](../path.py).

General constants are defined on [constants.py](constants.py).

For organization purposes, a enum was created (**ColumnNames** on [columns.py](columns.py)) to name a static name to:
- Unique id (like a base enum)
- Column original name identifiers
- Renamed name identifiers on frame (some do include empty values since they will be split)
- How to handle the columns 
 
Only the columns used are included on the enum


The handling method is also a enum (**HandlingMethods** on [column_handling_method.py](column_handling_method.py)) that maps the static name to common ways of handling columns. How to treate those common ways are defined on [column_handling_operations.py](column_handling_operations.py).

For splitting operations ([column_handling_split.py](column_handling_split.py)), a enum (**ColumnsAfterSplit**) maps a static name a **ColumnNames** value, as well as the future name. Usually two or more static values of the ColumnsAfterSplit values map to a single ColumnNames static value, representing the columns the ColumnNames value will be split into.

Methods for splitting each **ColumnNames** is defined on the enum.

Finally, [app.py](app.py):
1. Extracts the database csv file as a pandas 
2. Rename the columns
3. Create a distribution report over the raw data
4. Treats all the columns with common operations defined on [column_handling_split.py](column_handling_split.py)
5. Treats columns with defined splitting methods
6. Create statistical analysis over formatted result
7. Return prepared frame
