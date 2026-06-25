from typing import Optional
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Rule:
    premise: Optional[str]
    consequence: Optional[str]
    support: Optional[Decimal]
    confidence: Optional[Decimal]

def rule_str(rule: Rule) -> str:
    return f"If {rule.premise} then {rule.consequence} (support: {rule.support}, confidence: {rule.confidence})"