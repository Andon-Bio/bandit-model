"""Write a credit line for every paper behind a list of gels, with authors taken from PubMed Central's open bucket.

    python credits.py GELS.json OUT.md

GELS.json is a benchmark set.json, a gels.json, or trained_on.json.
"""

import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

BUCKET = "https://pmc-oa-opendata.s3.amazonaws.com/"


def paper(pmcid):
    """Authors, year and license link of a paper, or None when its record can't be read."""
    for version in ("1", "2", "3"):
        try:
            with urllib.request.urlopen(f"{BUCKET}{pmcid}.{version}/{pmcid}.{version}.xml", timeout=60) as r:
                front = ET.fromstring(r.read()).find(".//article-meta")
        except OSError:
            continue
        names = [f"{(n.findtext('given-names') or '').strip()} {(n.findtext('surname') or '').strip()}".strip()
                 for n in front.findall("./contrib-group/contrib[@contrib-type='author']/name")]
        links = [v for e in front.iter() for k, v in e.attrib.items() if k.endswith("href") and "creativecommons.org" in v]
        links += [e.text for e in front.iter() if e.text and "creativecommons.org/" in e.text and len(e.text) < 90]
        years = [int(y.text) for y in front.findall("./pub-date/year")]
        return {"authors": names, "year": min(years) if years else None, "license_link": links[0].strip() if links else None}


def main(source, target):
    data = json.loads(Path(source).read_text())
    gels = data["labeled_gels"] if isinstance(data, dict) else data
    papers = {}
    for g in gels:
        pmcid = re.search(r"PMC\d+", g["id"]).group()
        entry = papers.setdefault(pmcid, {"title": g.get("paper") or g["title"], "doi": g["doi"], "license": g["license"], "gels": set()})
        entry["gels"].add(re.sub(r"-row\d+$", "", g["id"]))
    lines, gaps = [], []
    for pmcid, e in sorted(papers.items(), key=lambda x: x[1]["title"].lower()):
        found = paper(pmcid)
        if not found or not found["authors"] or not found["license_link"]:
            gaps.append(pmcid)
            found = found or {"authors": [], "year": None, "license_link": None}
        names = found["authors"]
        who = ", ".join(names[:3]) + (" and others" if len(names) > 3 else "") or "[authors not found]"
        terms = f"[{e['license']}]({found['license_link']})" if found["license_link"] else e["license"]
        n = len(e["gels"])
        lines.append(f"- {who} ({found['year']}). {e['title'].rstrip('.')}. https://doi.org/{e['doi']}. {terms}. {n} gel{'s' * (n > 1)}.")
    Path(target).write_text("\n".join(lines) + "\n")
    print(len(lines), "papers;", len(gaps), "without authors or a license link:", *gaps)


if __name__ == "__main__":
    main(*sys.argv[1:])
