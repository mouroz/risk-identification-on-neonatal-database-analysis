from rules_result_filtering.base.constants import CONSEQUENCE, PREMISE, SUPPORT
from rules_result_filtering.base.set_parser import parse_set


def _contains_attribute(items, attr):
    return attr in items


def _exceeds_size(items, max_size):
    return len(items) > max_size


def _has_removed_attribute(premise, consequence, attributes_to_remove):
    return any(attr in premise or attr in consequence for attr in attributes_to_remove)

#--------------------------------

def _respects_set_size(premise, consequence, max_set_size=None, min_set_size=None):
    if max_set_size is not None:
        if _exceeds_size(premise, max_set_size) or _exceeds_size(consequence, max_set_size):
            return False

    if min_set_size is not None:
        if len(premise) <= min_set_size and len(consequence) <= min_set_size:
            return False

    return True


def keep_by_rule_shape(row, attributes_to_remove=None, max_set_size=None, min_set_size=None):
    premise = parse_set(row[PREMISE])
    consequence = parse_set(row[CONSEQUENCE])

    if attributes_to_remove and _has_removed_attribute(premise, consequence, attributes_to_remove):
        return False

    return _respects_set_size(
        premise,
        consequence,
        max_set_size=max_set_size,
        min_set_size=min_set_size,
    )

#--------------------------------

def _match_location(found_premise, found_consequence, where):
    if where == "premise":
        return found_premise
    if where == "consequence":
        return found_consequence
    if where == "both":
        return found_premise and found_consequence
    if where == "either":
        return found_premise or found_consequence
    if where == "xor":
        return found_premise != found_consequence

    return False


def keep_by_substring(row, substrings, where="both"):
    premise = row[PREMISE]
    consequence = row[CONSEQUENCE]

    found_premise = any(sub in premise for sub in substrings)
    found_consequence = any(sub in consequence for sub in substrings)

    return _match_location(found_premise, found_consequence, where)


def keep_by_string_match(row, substrings, where="both"):
    premise = row[PREMISE]
    consequence = row[CONSEQUENCE]

    found_premise = any("{" + sub + "}" == premise for sub in substrings)
    found_consequence = all(sub not in consequence for sub in substrings)

    return _match_location(found_premise, found_consequence, where)

#--------------------------------

def keep_by_min_support(row, min_support):
    return float(row[SUPPORT]) >= min_support
