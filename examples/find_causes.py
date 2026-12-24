"""Find the causes of disruptions in Dutch messages, with the names in the vocabulary.

    termloom export digest -o digest.json
    python examples/find_causes.py digest.json "Door een seinstoring rijden er minder treinen."

It only needs Python. It shows that the vocabulary is of use without any table: another language or
a new name in the vocabulary changes what it finds, and this file stays the same.
"""

import json
import re
import sys


def names(digest: dict, lang: str = "nl") -> dict[str, dict]:
    """Every name of a cause in ``lang``, in lower case, with its term."""
    terms = {e["iri"]: e for e in digest["entities"]}
    found = {}
    for term in terms.values():
        above = list(term.get("broader", []))
        while above and not above[0].endswith("/cause"):
            above = terms[above[0]].get("broader", [])
        if above:
            labels = [term["name"].get(lang), *term.get("otherNames", {}).get(lang, [])]
            found |= {label.lower(): term for label in labels if label}
    return found


def causes(message: str, known: dict[str, dict]) -> list[dict]:
    """The causes that ``message`` names. The longest name wins, so a "sein- en wisselstoring"
    isn't also a "wisselstoring"."""
    rest, found = message.lower(), []
    for name in sorted(known, key=len, reverse=True):
        rest, times = re.subn(rf"(?<![\w-]){re.escape(name)}(?!\w)", " ", rest)
        if times and known[name] not in found:
            found.append(known[name])
    return found


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as file:
        known = names(json.load(file))
    for message in sys.argv[2:]:
        print(message)
        for term in causes(message, known) or [None]:
            print("  ->", f"{term['name']['en']}  {term['iri']}" if term else "no cause found")
