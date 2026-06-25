from rules_result_filtering.base.predicates import (
    keep_by_min_support,
    keep_by_rule_shape,
    keep_by_string_match,
    keep_by_substring,
)


def _keep(df, keep_row):
    """
    Mantém apenas as linhas de ``df`` para as quais ``keep_row(row)`` é True.

    Retorna um novo DataFrame, removendo as linhas que não atendem ao filtro,
    de modo que filtros possam ser aplicados sucessivamente sobre o resultado.
    """
    if df.empty:
        return df.copy()

    mask = df.apply(keep_row, axis=1)
    return df[mask].reset_index(drop=True)


def filter_rules(df, attributes_to_remove=None, max_set_size=None, min_set_size=None):
    """
    Remove atributos indesejados e filtra por tamanho dos conjuntos
    premissa/consequência.
    """
    return _keep(
        df,
        lambda row: keep_by_rule_shape(
            row,
            attributes_to_remove=attributes_to_remove,
            max_set_size=max_set_size,
            min_set_size=min_set_size,
        ),
    )


def filter_by_substring(df, substrings, where="both"):
    """
    Mantém apenas as linhas que contêm alguma das substrings.

    where aceita: "premise", "consequence", "both", "either" ou "xor".
    """
    return _keep(df, lambda row: keep_by_substring(row, substrings, where=where))


def filter_by_string_match(df, substrings, where="both"):
    """
    Mantém apenas as linhas que correspondem exatamente às substrings.

    where aceita: "premise", "consequence", "both" ou "either".
    """
    return _keep(df, lambda row: keep_by_string_match(row, substrings, where=where))


def filter_support(df, min_support):
    """
    Mantém apenas as linhas que têm suporte >= min_support.
    """
    return _keep(df, lambda row: keep_by_min_support(row, min_support))
