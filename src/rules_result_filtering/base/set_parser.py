def parse_set(text):
    """
    Converte "{a, b, c}" -> ["a", "b", "c"].
    """
    text = text.strip()
    if text.startswith("{") and text.endswith("}"):
        text = text[1:-1]

    if not text:
        return []

    return [x.strip() for x in text.split(",")]


def format_set(items):
    """
    Converte ["a", "b"] -> "{a, b}".
    """
    return "{" + ", ".join(items) + "}"
