import xml.etree.ElementTree as ET
from typing import List
from decimal import Decimal

from src.xml_rules_translator.rule import Rule, rule_str


    

banned_premises = [
    # table.ColumnNames.LANGUAGE_DOMAIN_ABNORMAL.value.label,
    # table.ColumnNames.COGNITIVE_DOMAIN_ABNORMAL.value.label,
    # table.ColumnNames.PERCEPTUAL_DOMAIN_ABNORMAL.value.label,
    # table.ColumnNames.FINE_MOTOR_ABNORMAL.value.label,
    # table.ColumnNames.COARSE_MOTOR_ABNORMAL.value.label,
]


def is_banned(premise: str, banned_list: List[str]):
    return any(item in banned_list for item in premise)



# Parse xml into a list of rules. 
# Rules are found inside a "rules" grouping, as each children element named "rule"
# If a "rule" element is missing any of the required fields, a ValueError is thrown
# Ignores premises that are in the banned_premises list
def xml_to_rules(xml_name: str) -> List[Rule]:
    
    tree = ET.parse(xml_name)
    root = tree.getroot()


    rules:List[Rule] = []
    
    # print(f"banned premises: {banned_premises}", end="\n\n")
    
    for rule_elem in root.find('rules').findall('rule'):
        premise = rule_elem.findtext("premise")
        consequence = rule_elem.findtext("consequence")
        support_str = rule_elem.findtext("support")
        confidence_str = rule_elem.findtext("confidence")

        # Convert support/confidence to Decimal with 2 decimal places
        support = Decimal(support_str).quantize(Decimal('0.01')) if support_str else None
        confidence = Decimal(confidence_str).quantize(Decimal('0.01')) if confidence_str else None
        
   
        rule = Rule(
            premise=premise,
            consequence=consequence,
            support=support,
            confidence=confidence
        )

        if not premise or not consequence or not support or not confidence:
            ValueError(f"Incomplete rule data in XML: {rule_str(rule)}")

        
        # print(rule.premise, end='')
        if not is_banned(rule.premise, banned_premises):
            rules.append(rule)
            # print(" added", end='')
        # print(end="\n")
            
    
    return rules