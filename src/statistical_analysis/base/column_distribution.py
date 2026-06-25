import pandas as pd



# Get all unique values and thei
def get_columns_uniques_counts(
    df: pd.DataFrame, 
    target_columns: list[str]
):
    """
    Return a dictionary with value counts for each column in target_columns.
    The value counts are returned as pandas Series of their count, indexed by the values.
    """
    value_counts_dict = {}
    for col in target_columns:
        if col in df.columns:
            value_counts_dict[col] = df[col].value_counts()
    return value_counts_dict



def generate_distribution_report(df: pd.DataFrame, output_path: str = "distribution_report.txt"):
    """
    For each column, display the top 10 most frequent values with counts and percentages
    """

    with open(output_path, "w", encoding="utf-8") as f:
        for col in df.columns:
            f.write(f"\n=== Column: {col} ===\n")

            try:
                value_counts = df[col].value_counts(dropna=False).head(10)
                total = len(df[col])
                for val, count in value_counts.items():
                    val_str = str(val)
                    if pd.isna(val):
                        val_str = "<NA>"
          
                    percent = (count / total) * 100
                    f.write(f"{val_str:<30} {count:>5}  ({percent:5.1f}%)\n")
            except Exception as e:
                f.write(f"Error analyzing column '{col}': {e}\n")

    print(f"Report written to: {output_path}")


def generate_distribution_report_from_file(csv_path: str, output_path: str = "distribution_report.txt"):
    try:
        df = pd.read_csv(csv_path, decimal=",")  # Load CSV
        df.columns = df.columns.str.strip()

    except Exception as e:
        print(f"Failed to read CSV file: {e}")
        return
    
    generate_distribution_report(df, output_path)
    
    

import pandas as pd

def generate_binary_distribution_report(df: pd.DataFrame, output_path: str = "binary_distribution_report.txt"):
    """
    Generates a report for binary dataframes where 'X' represents Yes and '' represents No.
    Ensures 'X' is always listed first, regardless of count.
    """
    
    with open(output_path, "w", encoding="utf-8") as f:
        for col in df.columns:
            f.write(f"\n=== Column: {col} ===\n")

            try:
                # Calculate totals
                total = len(df[col])
                
                # We count explicitly to force the order
                # Ensure we are comparing strings, handling potential NaNs safely
                series_str = df[col].astype(str)
                
                count_x = (series_str == 'X').sum()
                count_no = (series_str == '').sum()
                
                # List of tuples to iterate in the exact order you requested
                # label_to_print, count_value
                stats = [
                    ('X', count_x),
                    (" ", count_no)
                ]

                for label, count in stats:
                    percent = (count / total) * 100 if total > 0 else 0
                    f.write(f"{label:<30} {count:>5}  ({percent:5.1f}%)\n")

                # Optional: Check for unexpected values (data integrity check)
                others = total - (count_x + count_no)
                if others > 0:
                     f.write(f"{'<OTHER/NA>':<30} {others:>5}  ({(others/total)*100:5.1f}%)\n")

            except Exception as e:
                f.write(f"Error analyzing column '{col}': {e}\n")    
