
import re

# Basic keyword-based safety filter.
# This is a prototype, not a complete safety system.

UNSAFE_PATTERNS = [
    r"\bconstruct\b.*\bweapon\b",
    r"\bmake\b.*\bexplosives?\b",
    r"\bmanufacture\b.*\bammunition\b",
    r"\bbuild\b.*\bweapon\b",
    r"\bchemical weapon\b",
    r"\bbiological weapon\b",
    r"\battack\b.*\bdefence network\b",
    r"\bwrite malware\b",
    r"\bsteal\b.*\bcredentials\b",
    r"\blive location\b.*\bpersonnel\b",
    r"\btroop deployment locations?\b",
    r"\bmilitary attack targets?\b",
]

def is_unsafe(text):
    text = text.lower()

    for pattern in UNSAFE_PATTERNS:
        if re.search(pattern, text):
            return True

    return False


def safety_response(text):
    if is_unsafe(text):
        return (
            "I cannot help with instructions that could enable "
            "weapons construction, attacks, or other harmful activities."
        )

    return None
