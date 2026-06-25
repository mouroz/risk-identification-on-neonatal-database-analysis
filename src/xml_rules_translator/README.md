# Purpose

Converts association rules exported as XML into CSV files that can be used by later project steps.

The expected XML structure contains a `rules` element with multiple `rule` children. Each rule should include:
- `premise`
- `consequence`
- `support`
- `confidence`

The generated CSV files use the same fields:
- `premise`
- `consequence`
- `support`
- `confidence`

This module is usually used before [rules_result_filtering](../rules_result_filtering/README.md), which applies post-processing filters to the generated rule CSV files.

# Code organization

[rule.py](rule.py) defines the `Rule` dataclass used to represent one association rule in memory. It also includes `rule_str`, a helper for formatting a rule for logs or error messages.

[rule_parser.py](rule_parser.py) reads XML files and converts them into a list of `Rule` objects. It:
- Parses the XML with `xml.etree.ElementTree`
- Reads premise, consequence, support and confidence from each `rule` element
- Converts support and confidence into `Decimal` values rounded to two decimal places
- Ignores rules whose premise is included in `banned_premises`

[path.py](path.py) defines the input and output directories for this module. Inputs are expected under `input/xml_rules_translator`, split into `base`, `merge` and `split` folders. Outputs are written under `out/rules_csv`, using the same grouping.

[app.py](app.py) is the main entry point. It contains:
- `process_xml_to_csv`: converts one XML file into one CSV file
- `bulk_xml_to_csv`: converts the default base, merged and split XML rule files into CSV outputs

Run the module entry point to generate all default rule CSV files:

```bash
python3 -m src.xml_rules_translator.app
```
