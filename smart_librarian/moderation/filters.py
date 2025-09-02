import re
bad_word_patterns = [r"\bidiot\b", r"\bstupid\b"]

def is_offensive(text: str) -> bool:
    text = text.lower()
    return any(re.search(p, text) for p in bad_word_patterns)
