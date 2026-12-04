"""Rebuild _data/publications.json from OpenAlex plus manual edits in pubs_config.json.

Usage: python3 scripts/update_pubs.py
Standard library only. Review the diff before committing; OpenAlex is good but not perfect.
"""
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "scripts" / "pubs_config.json").read_text())
OUT = ROOT / "_data" / "publications.json"

CATEGORY = {
    "article": "article", "review": "article", "letter": "article",
    "data-paper": "article", "preprint": "preprint", "dataset": "dataset",
    "dissertation": "thesis", "report": "report",
}


def fetch_works(author_id):
    url = (f"https://api.openalex.org/works?filter=author.id:{author_id}"
           "&per-page=200&select=id,doi,title,publication_year,type,authorships,"
           "primary_location,best_oa_location,biblio")
    req = urllib.request.Request(url, headers={"User-Agent": "personal-site-pubs/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)["results"]


def short_name(display):
    """'Tyler J. Hoecker' -> 'Hoecker, T. J.'"""
    parts = display.replace(".", ". ").split()
    if len(parts) < 2:
        return display
    last = parts[-1]
    initials = " ".join(p[0].upper() + "." for p in parts[:-1] if p[0].isalpha())
    return f"{last}, {initials}"


def trim_authors(names, self_name, max_n):
    if len(names) <= max_n:
        return names
    keep = names[:max_n - 1]
    idx = next((i for i, n in enumerate(names) if n.startswith(self_name + ",")), None)
    if idx is not None and idx >= max_n - 1:
        keep += ["…", names[idx]]
    return keep + [f"et al. ({len(names)} authors)"]


def clean(text):
    return re.sub(r"<[^>]+>", "", text or "").strip()


def build():
    entries = []
    for w in fetch_works(CONFIG["openalex_author"]):
        wid = w["id"].rsplit("/", 1)[-1]
        if wid in CONFIG["exclude"]:
            continue
        loc = w.get("primary_location") or {}
        src = loc.get("source") or {}
        oa = w.get("best_oa_location") or {}
        b = w.get("biblio") or {}
        fixes = CONFIG.get("name_fixes", {})
        names = [short_name(a["author"]["display_name"]) for a in w["authorships"]]
        names = [fixes.get(n, n) for n in names]
        e = {
            "id": wid,
            "title": clean(w["title"]),
            "authors": trim_authors(names, CONFIG["self_name"], CONFIG["max_authors"]),
            "year": w["publication_year"],
            "venue": src.get("display_name") or "",
            "volume": b.get("volume"),
            "issue": b.get("issue"),
            "pages": "–".join(dict.fromkeys(x for x in [b.get("first_page"), b.get("last_page")] if x)) or None,
            "doi": (w.get("doi") or "").replace("https://doi.org/", "") or None,
            "oa_url": oa.get("pdf_url") or oa.get("landing_page_url"),
            "category": CATEGORY.get(w["type"], "other"),
        }
        e.update(CONFIG["overrides"].get(wid, {}))
        entries.append(e)
    entries += CONFIG["extra"]
    for e in entries:
        e["first_author"] = bool(e["authors"]) and e["authors"][0].startswith(CONFIG["self_name"] + ",")
    entries.sort(key=lambda e: (-e["year"], e["title"].lower()))
    OUT.write_text(json.dumps(entries, indent=2, ensure_ascii=False) + "\n")
    counts = {}
    for e in entries:
        counts[e["category"]] = counts.get(e["category"], 0) + 1
    print(f"Wrote {len(entries)} entries to {OUT.relative_to(ROOT)}: {counts}")


if __name__ == "__main__":
    build()
