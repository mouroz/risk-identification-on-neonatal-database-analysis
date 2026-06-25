import sys

from src.statistical_analysis.base.column_distribution import *

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m py.analysis.raw_csv_distribution <csv_file_path>")
        sys.exit(1)

    csv_file_path = sys.argv[1]
    generate_distribution_report(csv_file_path)
