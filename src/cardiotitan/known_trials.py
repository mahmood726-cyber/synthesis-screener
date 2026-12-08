"""Update reviews: mark records that report a trial the review already has.

This only sorts. It never excludes a record. A record is linked when
  - it carries a known registration number and no unknown one, or
  - its title names a known trial acronym and it carries no unknown registration number.
Acronyms are matched case-sensitively as whole words ("SOUL" does not match "soul"), and only in the title, because the
abstract of a new trial often names earlier trials."""
import re

NCT = re.compile(r"\bNCT\d{8}\b")


def linked_trials(record: dict, known: dict) -> list:
    """record: {title, abstract?, nct?}; known: {acronym: registration number or None}. Returns the linked acronyms."""
    if not known:
        raise ValueError("no known trials given")
    title = record["title"]
    ids = set(NCT.findall(" ".join(str(record.get(k) or "") for k in ("nct", "title", "abstract"))))
    if ids - {n for n in known.values() if n}:
        return []
    return sorted(a for a, n in known.items()
                  if (n and n in ids) or re.search(rf"(?<![A-Za-z0-9-]){re.escape(a)}(?![A-Za-z0-9]|-\d)", title))
