#!/usr/bin/env python
"""Print _data/cv.yml with publication sections built from _bibliography/papers.bib.

RenderCV reads only one YAML file, so this lets the PDF list the same papers as the website
without copying them by hand. Used by .github/workflows/render-cv.yml. Run from the repository root:

    python bin/add_publications_to_cv.py > tmp/cv.yml
"""

import sys

import yaml
from pybtex.database import parse_file

CV_FILE = "_data/cv.yml"
BIB_FILE = "_bibliography/papers.bib"
CONFIG_FILE = "_config.yml"


def load_yaml(path):
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def format_author(person, scholar):
    first = " ".join(person.first_names + person.middle_names)
    last = " ".join(person.prelast_names + person.last_names + person.lineage_names)
    name = f"{first} {last}".strip()
    # Same rule as _layouts/bib.liquid: the site owner's names come from `scholar` in _config.yml.
    is_owner = last in scholar["last_name"] and (not first or first in scholar["first_name"])
    return f"**{name}**" if is_owner else name


def format_venue(fields):
    venue = fields.get("journal") or fields.get("booktitle")
    if not venue:
        return None
    if "volume" in fields:
        venue += f" {fields['volume']}"
        if "number" in fields:
            venue += f"({fields['number']})"
    if "pages" in fields:
        venue += f", {fields['pages'].replace('--', '–')}"
    return venue


def to_publication(entry, scholar):
    fields = entry.fields
    venue = format_venue(fields)
    note = fields.get("note")
    publication = {
        "title": " ".join(fields["title"].split()),
        "authors": [format_author(person, scholar) for person in entry.persons["author"]],
        "journal": venue or note,
        "summary": note if venue else None,
        "doi": fields.get("doi"),
        "date": int(fields["year"]),
    }
    return {key: value for key, value in publication.items() if value}


def main():
    cv = load_yaml(CV_FILE)
    scholar = load_yaml(CONFIG_FILE)["scholar"]
    international, domestic = [], []
    for entry in parse_file(BIB_FILE, bib_format="bibtex").entries.values():
        # Same rule as _includes/publication_groups.liquid.
        group = domestic if entry.fields.get("region") == "domestic" else international
        group.append(to_publication(entry, scholar))
    sections = {"International Publications": international, "Domestic Publications (Korea)": domestic}
    for title, publications in sections.items():
        if publications:
            # Newest first; papers of the same year keep their order in the .bib file, as on the website.
            cv["cv"]["sections"][title] = sorted(publications, key=lambda publication: -publication["date"])
    sys.stdout.reconfigure(encoding="utf-8")
    yaml.safe_dump(cv, sys.stdout, allow_unicode=True, sort_keys=False, width=1000)


if __name__ == "__main__":
    main()
