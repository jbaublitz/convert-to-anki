def site(word: str) -> list[str]:
    """
    Return a French dictionary iframe.
    """
    return [
        f"https://www.le-dictionnaire.com/definition/{word}",
        f"https://www.conjugaison.com/verbe/{word}.html",
    ]
