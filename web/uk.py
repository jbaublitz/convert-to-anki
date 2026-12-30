def site(word: str) -> list[str]:
    """
    Return a Ukrainian dictionary iframe.
    """
    return [
        f"https://www.goroh.pp.ua/%D0%A1%D0%BB%D0%BE%D0%B2%D0%BE%D0%B7%D0%BC%D1%96%D0%BD%D0%B0/{word.replace("\u0301", "")}"
    ]
