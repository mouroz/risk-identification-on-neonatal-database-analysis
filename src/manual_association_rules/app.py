"""Example implementations for the manual association-rule helpers.

This file is intentionally separate from the reusable library code in
``base/``. Everything here is example/usage code wired to specific dataset
columns and output files, so it can be moved out of the module at any time
without affecting the calculation functions.

Run one of the examples with::

    python -m src.manual_association_rules.app <manual|cross|premise>
"""
import sys

import pandas as pd

from src.manual_association_rules.singleton.association import pair_binary_stats
from src.manual_association_rules.singleton.association import calculate_cross_rules, bulk_pair_binary_stats
from manual_association_rules.singleton.conf_lift_table import (
    build_consequence_table,
    build_cross_table,
    append_averages,
    format_conf_lift,
)


def main_cross():
    df = pd.read_csv('cleaned.csv')

    cols = ['(BC)Language', '(BC)Cognitive.Domain', '(BC)Fine.Motor', '(BC)Coarse.Motor', '(BC)Perceptual']
    total_objects = len(df)

    results = calculate_cross_rules(df, cols, total_objects)

    table = build_cross_table(results, cols)
    table = append_averages(table, axis=0)

    format_conf_lift(table).to_csv('cross_association_table.csv')


def pre_con_main(df,premise,consequence,axis=0): 
    results = bulk_pair_binary_stats(df, premise, consequence, len(df))

    table = build_consequence_table(results, premise, consequence, is_a_to_b=True)
    return append_averages(table, axis=axis)

    # Keep only consequences whose average support clears the threshold.
    # table = table.loc[:, table.loc["Media_Suporte"] >= 0.08]

    # format_conf_lift(table).T.to_csv('consequence_vs_premise_table.csv')


EXAMPLES = {
    "cross": main_cross,
    "premise": pre_con_main,
}


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in EXAMPLES:
        print(f"Usage: python -m src.manual_association_rules.app <{'|'.join(EXAMPLES)}>")
        sys.exit(1)

    EXAMPLES[sys.argv[1]]()
