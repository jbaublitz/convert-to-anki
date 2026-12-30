"""
Handles web scraping.
"""

import os

from config import Entry
from web import fr, ro, ru, uk, es


def generate_iframes(lang: str, word: str) -> list[str]:
    """
    Generate iframes for the flashcards based on the language for the set.
    """
    if lang == "es":
        return es.site(word)
    elif lang == "fr":
        return fr.site(word)
    elif lang == "ro":
        return ro.site(word)
    elif lang == "ru":
        return ru.site(word)
    elif lang == "uk":
        return uk.site(word)
    else:
        return []
