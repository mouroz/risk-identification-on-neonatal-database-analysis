
import csv
from typing import List
from dataclasses import asdict
import os

import pandas as pd

from src.xml_rules_translator.rule import Rule
from src.xml_rules_translator.rule_parser import xml_to_rules


def process_xml_to_frame(source_xml: str) -> pd.DataFrame:
    rules: List[Rule] = xml_to_rules(source_xml)

    rules.sort(key=lambda r: (-r.confidence, -r.support))

    return pd.DataFrame(
        [asdict(rule) for rule in rules],
        columns=["premise", "consequence", "support", "confidence"],
    )


# Read a single xml file. 
# ValueError is thrown if xml is malformed as specified in rule_parser.py
def process_xml_to_csv(source_xml: str, dest_csv: str):
    rules: List[Rule] = xml_to_rules(source_xml)

    rules.sort(key=lambda r: (-r.confidence, -r.support))
    
    with open(dest_csv, 'w', newline='') as csvfile:
        fieldnames = ['premise', 'consequence', 'support', 'confidence']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)

        writer.writeheader()
        for rule in rules:
            writer.writerow(asdict(rule))

    print(f"Wrote {len(rules)} rules to {dest_csv}")



 
