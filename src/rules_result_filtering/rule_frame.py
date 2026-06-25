from pathlib import Path

import pandas as pd

from rules_result_filtering.base.filters import (
    filter_by_string_match,
    filter_by_substring,
    filter_rules,
    filter_support,
)


class RuleFrame:
    """
    Wrapper pandas para filtragem sucessiva de regras de associação.

    Cada método de filtragem retorna um novo ``RuleFrame`` contendo apenas as
    linhas que passam no filtro. As linhas que não atendem ao filtro são
    removidas, e o resultado pode ser filtrado novamente, permitindo encadear
    filtros de forma sucessiva:

        RuleFrame.read_csv(source_csv) \\
            .by_rule_shape(max_set_size=2, min_set_size=1) \\
            .by_substring(domains, where="xor") \\
            .by_support(0.1) \\
            .write_csv(output_csv)
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df

    @classmethod
    def read_csv(cls, path) -> "RuleFrame":
        return cls(pd.read_csv(path))

    def write_csv(self, path) -> "RuleFrame":
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.df.to_csv(path, index=False)
        return self

    def by_rule_shape(
        self, attributes_to_remove=None, max_set_size=None, min_set_size=None
    ) -> "RuleFrame":
        return RuleFrame(
            filter_rules(
                self.df,
                attributes_to_remove=attributes_to_remove,
                max_set_size=max_set_size,
                min_set_size=min_set_size,
            )
        )

    def by_substring(self, substrings, where="both") -> "RuleFrame":
        return RuleFrame(filter_by_substring(self.df, substrings, where=where))

    def by_string_match(self, substrings, where="both") -> "RuleFrame":
        return RuleFrame(filter_by_string_match(self.df, substrings, where=where))

    def by_support(self, min_support) -> "RuleFrame":
        return RuleFrame(filter_support(self.df, min_support))

    def __len__(self) -> int:
        return len(self.df)

    def __repr__(self) -> str:
        return f"RuleFrame({len(self.df)} rules)"
