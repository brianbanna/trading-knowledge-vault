#!/usr/bin/env python3
"""
Catalogue every note in the trading vault into 1 compact markdown index,
built to be loaded as context into a Claude project.

Usage:
    python3 _scripts/build_vault_index.py [output_path] [--commit COMMIT]

Default output: Vault_Index.md at the vault root.

Layout:
  header      date, source commit, totals, counts per group and per hub,
              notes added since the previous index
  groups      1 line per note, title then a 1 sentence summary
  deepest     the 30 longest notes with their path, to load in full

Freight notes (linked from the Freight and Shipping hub or tagged #freight) get their
own group, pulled out of their folder group. Index pages (hubs, MOCs,
checklists) are kept apart so the note count means concept notes.
"""
import os
import re
import sys
import json
from pathlib import Path
from datetime import date

VAULT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = VAULT / "Vault_Index.md"
CURATED_PATH = Path(__file__).resolve().parent / "summaries.json"
CURATED = json.loads(CURATED_PATH.read_text(encoding="utf-8")) if CURATED_PATH.exists() else {}

FOLDER_GROUPS = [
    ("01-Concepts/market-structure", "Market structure"),
    ("01-Concepts/pricing-and-valuation", "Pricing and valuation"),
    ("01-Concepts/microstructure", "Microstructure"),
    ("01-Concepts/risk", "Risk"),
    ("01-Concepts/macro", "Macro"),
    ("01-Concepts/quantitative", "Quantitative"),
    ("02-Instruments", "Instruments"),
    ("03-Markets", "Markets"),
    ("04-Strategies", "Strategies"),
    ("05-People-and-Firms", "People and firms"),
    ("06-Data-and-Indicators", "Data and indicators"),
    ("07-Infrastructure", "Infrastructure"),
    ("10-Cases", "Cases"),
    ("11-Interview-Drills", "Interview drills"),
    ("Physical commodities", "Physical commodities"),
]
FREIGHT = "Freight and shipping"
INDEX = "Index pages"
GROUP_ORDER = [
    "Market structure", "Pricing and valuation", "Microstructure", "Risk",
    "Macro", "Quantitative", FREIGHT, "Instruments", "Markets", "Strategies",
    "People and firms", "Data and indicators", "Infrastructure", "Cases",
    "Interview drills", "Physical commodities", INDEX,
]

SKIP_DIRS = {"_templates", "_hubs", "_scripts", ".git", ".obsidian", ".claude", ".trash"}
FREIGHT_HUB = "Freight and Shipping"
# Index pages that still deserve a full load and a place in Deepest notes.
KEY_MAPS = {"Market and Desk Map"}
DEEPEST_N = 30
WIKILINK = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]+)?\]\]")


def split_frontmatter(text):
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[1], parts[2]
    return "", text


def clean_inline(s):
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = s.replace("**", "").replace("__", "").replace("`", "")
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.strip()


def first_sentence(para):
    para = para.strip()
    m = re.match(r"(.+?[.!?])(\s|$)", para)
    if m:
        sent = m.group(1).strip()
        if len(sent) < 25 and len(para) > len(sent):
            m2 = re.match(r"(.+?[.!?]){2}", para)
            if m2:
                sent = m2.group(0).strip()
        return sent.rstrip(".")
    return para[:200].strip()


def title_of(text, path):
    m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    t = m.group(1).strip() if m else path.stem
    return re.sub(r"^00\s+", "", t)


def is_index_page(front, body, path):
    return (
        path.name.startswith("00 ")
        or re.search(r"^#+\s*Starter concept checklist", body, re.I | re.M) is not None
    )


def summary_of(body, title):
    if re.search(r"^#+\s*Starter concept checklist", body, re.I | re.M):
        topic = re.sub(r"\bindex\b", "", title, flags=re.I).strip()
        return f"Index and starter concept checklist for {topic}"
    lines = body.split("\n")
    start = next((i for i, ln in enumerate(lines) if re.match(r"^#+\s*Definition\b", ln, re.I)), None)
    if start is not None:
        para = []
        for ln in lines[start + 1:]:
            if re.match(r"^#+\s", ln):
                break
            if not ln.strip():
                if para:
                    break
                continue
            para.append(ln.strip())
        if para:
            return first_sentence(clean_inline(" ".join(para)))
    para = []
    for ln in lines:
        st = ln.strip()
        if st.startswith("#") or not st:
            if para:
                break
            continue
        if st[:1] in "|>-*`":
            continue
        para.append(st)
    return first_sentence(clean_inline(" ".join(para))) if para else ""


def hub_membership():
    hubs = {}
    hub_dir = VAULT / "_hubs"
    if hub_dir.exists():
        for f in sorted(hub_dir.glob("*.md")):
            for target in WIKILINK.findall(f.read_text(encoding="utf-8", errors="ignore")):
                hubs.setdefault(target.strip().split("/")[-1], []).append(f.stem)
    return hubs


def collect():
    hubs = hub_membership()
    notes = []
    for folder, group in FOLDER_GROUPS:
        base = VAULT / folder
        if not base.exists():
            continue
        for root, dirs, files in os.walk(base):
            dirs[:] = sorted(d for d in dirs if d.lower() not in SKIP_DIRS and not d.startswith("."))
            for f in sorted(files):
                if not f.endswith(".md"):
                    continue
                p = Path(root) / f
                text = p.read_text(encoding="utf-8", errors="ignore")
                front, body = split_frontmatter(text)
                title = title_of(text, p)
                rel = str(p.relative_to(VAULT))
                index = is_index_page(front, body, p)
                note_hubs = hubs.get(p.stem, [])
                if index:
                    g = INDEX
                elif (FREIGHT_HUB in note_hubs or re.search(r"#?freight\b", front)) and group not in ("Cases", "Interview drills"):
                    g = FREIGHT
                else:
                    g = group
                notes.append({
                    "title": title,
                    "summary": (CURATED.get(rel) or summary_of(body, title)).rstrip(". "),
                    "words": len(body.split()),
                    "rel": rel,
                    "group": g,
                    "index": index,
                    "hubs": note_hubs,
                })
    return notes


def previous_index(out):
    if not out.exists():
        return None, set()
    text = out.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"^Generated:\s*(\S+)", text, re.M)
    titles = set(re.findall(r"^- (.+?) — ", text, re.M))
    return (m.group(1) if m else None), titles


def main():
    args = sys.argv[1:]
    commit = ""
    if "--commit" in args:
        i = args.index("--commit")
        commit = args[i + 1]
        del args[i:i + 2]
    out = Path(args[0]).expanduser() if args else DEFAULT_OUT
    prev_date, prev_titles = previous_index(DEFAULT_OUT)

    notes = collect()
    concept = [n for n in notes if not n["index"]]
    cases = [n for n in concept if n["group"] == "Cases"]
    by_group = {g: sorted([n for n in notes if n["group"] == g], key=lambda n: n["title"].lower()) for g in GROUP_ORDER}
    hub_counts = {}
    for n in concept:
        for h in n["hubs"]:
            hub_counts[h] = hub_counts.get(h, 0) + 1
    no_hub = sum(1 for n in concept if not n["hubs"])

    L = ["# Vault Index", ""]
    L.append(f"Generated: {date.today().isoformat()}" + (f" from github.com/brianbanna/trading-knowledge-vault at {commit}" if commit else ""))
    L.append(f"Total notes: {len(concept)} ({len(concept) - len(cases)} concept notes, {len(cases)} case cards), plus {len(by_group[INDEX])} index pages")
    L.append("Cargill notes: 0. The vault is public and holds generic concepts only.")
    L += ["", "Counts by group:"]
    for g in GROUP_ORDER:
        if g != INDEX and by_group[g]:
            L.append(f"- {g}: {len(by_group[g])}")
    L += ["", "Counts by hub (a note can sit in more than 1): " + ", ".join(f"{h} {c}" for h, c in sorted(hub_counts.items(), key=lambda x: -x[1])) + f", no hub {no_hub}"]
    if prev_titles:
        new = sorted(n["title"] for n in notes if n["title"] not in prev_titles)
        L.append(f"Added since the {prev_date} index ({len(new)}): " + ("; ".join(new) if new else "none"))
    missing = [n["title"] for n in notes if not n["summary"]]
    if missing:
        L.append(f"Notes with no summary ({len(missing)}): " + "; ".join(missing))
    L += ["", "---", ""]

    for g in GROUP_ORDER:
        if not by_group[g]:
            continue
        L += [f"## {g} ({len(by_group[g])})", ""]
        for n in by_group[g]:
            L.append(f"- {n['title']} — {n['summary'] or '(no summary)'}")
        L.append("")

    pool = [n for n in notes if not n["index"] or n["title"] in KEY_MAPS]
    deepest = sorted(pool, key=lambda n: n["words"], reverse=True)[:DEEPEST_N]
    L += ["---", "", "# Deepest notes", "", f"The {DEEPEST_N} longest notes by word count, with their path. Load these in full when a question needs depth.", ""]
    for i, n in enumerate(deepest, 1):
        L.append(f"{i}. {n['title']} ({n['words']} words) `{n['rel']}`")
    L.append("")

    out.write_text("\n".join(L), encoding="utf-8")
    print(f"Wrote {out}: {len(concept)} notes, {len(by_group[INDEX])} index pages, {len(missing)} without summary")


if __name__ == "__main__":
    main()
