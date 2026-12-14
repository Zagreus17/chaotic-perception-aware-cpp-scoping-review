#!/usr/bin/env python3
"""Deterministic ingestion, deduplication, and PRISMA Stage-1 accounting script.

Usage:
    Place exported IEEE Xplore (.csv) and Scopus (.csv / .bib) files inside
    `raw_exports/` with filenames containing the database tag (`ieee` or `scopus`)
    and query block tag (`clusterA`, `clusterB`, `clusterC`, `clusterD`), then run:

        python ingest_exports.py

Outputs:
    - screening_queue.csv : Deduplicated records sorted for title/abstract screening.
    - Console printout of PRISMA Stage-1 retrieval and deduplication counts.
"""

import csv
import glob
import os
import re
from collections import Counter

RAW_DIR = "raw_exports"
OUT_CSV = "screening_queue.csv"


def norm_title(title: str) -> str:
    """Lowercase alphanumeric normalization for cross-database title matching."""
    return re.sub(r"[^a-z0-9]+", "", (title or "").lower())


def norm_doi(doi: str) -> str:
    """Lowercase DOI stripped of resolver URL prefixes."""
    d = (doi or "").strip().lower()
    d = re.sub(r"^https?://(dx\.)?doi\.org/", "", d)
    return d


def infer_cluster_and_db(filename: str):
    low = os.path.basename(filename).lower()
    db = "IEEE" if "ieee" in low else ("Scopus" if "scopus" in low else "Other")
    cluster = (
        "A" if ("clustera" in low or "_a" in low) else
        "B" if ("clusterb" in low or "_b" in low) else
        "C" if ("clusterc" in low or "_c" in low) else
        "D" if ("clusterd" in low or "_d" in low) else
        "Unassigned"
    )
    return db, cluster


def parse_csv_file(path: str):
    records = []
    db, cluster = infer_cluster_and_db(path)
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        reader = csv.DictReader(f)
        for row in reader:
            low_row = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            title = low_row.get("document title") or low_row.get("title") or low_row.get("article title") or ""
            authors = low_row.get("authors") or low_row.get("author") or ""
            year = low_row.get("publication year") or low_row.get("year") or ""
            venue = low_row.get("publication title") or low_row.get("source title") or low_row.get("journal") or ""
            doi = low_row.get("doi") or ""
            abstract = low_row.get("abstract") or ""
            if title:
                records.append({
                    "title": title, "authors": authors, "year": year,
                    "venue": venue, "doi": norm_doi(doi), "abstract": abstract,
                    "source_db": db, "cluster_hint": cluster, "raw_file": os.path.basename(path),
                })
    return records


def parse_bib_file(path: str):
    records = []
    db, cluster = infer_cluster_and_db(path)
    with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
        content = f.read()
    entries = re.split(r"\n(?=@\w+\s*\{)", content)
    for ent in entries:
        if not ent.strip().startswith("@"):
            continue

        def get_field(name):
            m = re.search(
                rf"\b{name}\s*=\s*(?:\{{((?:[^{{}}]|\{{[^{{}}]*\}})*)\}}|\"([^\"]*)\"|(\d+))",
                ent, re.IGNORECASE | re.DOTALL,
            )
            if not m:
                return ""
            val = m.group(1) or m.group(2) or m.group(3) or ""
            return re.sub(r"\s+", " ", val).strip(" {}")

        title = get_field("title")
        if title:
            records.append({
                "title": title,
                "authors": get_field("author"),
                "year": get_field("year"),
                "venue": get_field("journal") or get_field("booktitle"),
                "doi": norm_doi(get_field("doi")),
                "abstract": get_field("abstract"),
                "source_db": db,
                "cluster_hint": cluster,
                "raw_file": os.path.basename(path),
            })
    return records


def main():
    files = sorted(glob.glob(os.path.join(RAW_DIR, "*.csv")) + glob.glob(os.path.join(RAW_DIR, "*.bib")))
    if not files:
        print(f"No .csv or .bib files found in '{RAW_DIR}/'.")
        return

    all_recs = []
    db_counts = Counter()
    file_counts = Counter()
    for fp in files:
        recs = parse_csv_file(fp) if fp.endswith(".csv") else parse_bib_file(fp)
        all_recs.extend(recs)
        file_counts[os.path.basename(fp)] = len(recs)
        for r in recs:
            db_counts[r["source_db"]] += 1

    seen_dois, seen_titles = set(), set()
    unique = []
    dup_count = 0

    for r in all_recs:
        nt = norm_title(r["title"])
        nd = r["doi"]
        if (nd and nd in seen_dois) or (nt in seen_titles):
            dup_count += 1
            continue
        if nd:
            seen_dois.add(nd)
        seen_titles.add(nt)
        unique.append(r)

    unique.sort(key=lambda x: (x["cluster_hint"], -(int(x["year"]) if x["year"].isdigit() else 0), x["title"]))

    fieldnames = [
        "id", "cluster_hint", "year", "title", "authors", "venue", "doi",
        "source_db", "screen_decision", "exclude_reason", "abstract",
    ]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for idx, r in enumerate(unique, 1):
            w.writerow({
                "id": f"P{idx:04d}",
                "cluster_hint": r["cluster_hint"],
                "year": r["year"],
                "title": r["title"],
                "authors": r["authors"],
                "venue": r["venue"],
                "doi": r["doi"],
                "source_db": r["source_db"],
                "screen_decision": "PENDING",
                "exclude_reason": "",
                "abstract": r["abstract"],
            })

    print("=== PRISMA STAGE 1 SUMMARY ===")
    for fn, cnt in sorted(file_counts.items()):
        print(f"  Raw file {fn:<28}: {cnt}")
    for db, cnt in sorted(db_counts.items()):
        print(f"  Retrieved from {db:<8}: {cnt}")
    print(f"  Total raw retrieved   : {len(all_recs)}")
    print(f"  Duplicates removed    : {dup_count}")
    print(f"  Unique to screen      : {len(unique)}")
    print(f"Saved screening queue to: {OUT_CSV}")


if __name__ == "__main__":
    main()
