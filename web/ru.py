def site(word: str) -> list[str]:
    """
    Return a Russian dictionary iframe.
    """
    return [f"https://udarenieru.ru/index.php?doc={word.replace("\u0301", "")}"]
