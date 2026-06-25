# General Pipeline of Operations:

## [preprocessing](preprocessing/)

Outputs are generated under [out](../out).

Calls a general pipepile for established pre-processing

This project attempted organizing the data in many different ways. In the end, we opted to only extracting the table, without merging or splitting the domains afterwards to discover new rules .

The [statistical analysis](statistical_analysis/README.md) module is called in between to analyse raw and formatted data.

## Lattice Miner

The results are then properly formatted and inputed into the **Lattice Miner** v2.0 program, found on [[https://github.com/LarimUQO/lattice-miner]]. The program receives the data alongside provided minimum for support and confidence, and outputs a xml with all the rules found.

## [xml_rules_translator](xml_rules_translator)

For easier analysis, the xml rules are converted into csv format, including columns for premise, consequence, support and confidence.

## [rules_result_filtering](rules_result_filtering)

Finally, the csv is read back as a dictionary, and filters are applied to take further look into the data. There are no general steps here, many different filterings can be applied to look at the data you want. The filtered outputs are then generated

# Additional Modules

## [manual_association_rules](manual_association_rules)

This additional module fixes one main problem of the Lattice Miner: it does not provide Lift or other metrics we could want to look into later. For that reason we can select the rules we want to look into, and calculate the support, confidence and lift manually. 

The module was also used on the creation of the tables, as the program prioritizes rules with maximal consequence over simpler rules/

# Jupyter File and [path.py](path.py)

These files organize where the input and outputs are expected to go as well as the execution pipeline