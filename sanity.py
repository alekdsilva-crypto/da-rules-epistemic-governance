#!/usr/bin/env python3
"""Sanity checks for the Da Rules repository.

Catches the things the schema validators cannot:

  1. Links       every relative link and #anchor in every Markdown file resolves
  2. Counts      card counts stated in the READMEs/CHANGELOG match the data files
  3. Versions    CITATION.cff, table_rules.json, CHANGELOG, README badge and spec agree
  4. Deck PDF    every card in the data appears in the printable PDF (needs pdftotext;
                 skipped with a warning when it is not installed)

Standard library only. Run from anywhere:

    python sanity.py

Exit status is 1 if any check fails, 0 otherwise (warnings do not fail the run).
For schema validation of the card and run files, use scripts/validate_repo.py.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent
PKG = ROOT / "da-rules-epistemic-governance"  # folder that holds data/, docs/, deck/, ...
DATA = PKG / "data"
DECK = PKG / "deck" / "Da_Rules_Complete_Rulebook_90_Card_Deck.pdf"

RESULTS = {"fail": 0, "warn": 0}


def ok(msg: str) -> None:
    print(f"[OK]   {msg}")


def fail(msg: str) -> None:
    RESULTS["fail"] += 1
    print(f"[FAIL] {msg}")


def warn(msg: str) -> None:
    RESULTS["warn"] += 1
    print(f"[WARN] {msg}")


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in read(path).splitlines() if line.strip()]


def norm(text: str) -> str:
    """Lowercase and drop everything except letters and digits, so line wraps and punctuation never matter."""
    return re.sub(r"[^a-z0-9]", "", text.lower())


# --------------------------------------------------------------------------- 1. links


def strip_fences(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def slug(heading: str) -> str:
    """GitHub-style heading anchor."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def anchors_of(path: Path) -> set[str]:
    seen: dict[str, int] = {}
    found: set[str] = set()
    for heading in re.findall(r"^#{1,6}\s+(.*?)\s*#*\s*$", strip_fences(read(path)), flags=re.M):
        base = slug(heading)
        count = seen.get(base, 0)
        found.add(base if count == 0 else f"{base}-{count}")
        seen[base] = count + 1
    return found


def check_links() -> None:
    print("\n== 1. Markdown links and anchors ==")
    checked = broken = 0
    for md in sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts):
        for target in re.findall(r"\]\(([^)\s]+)\)", strip_fences(read(md))):
            if re.match(r"(https?:|mailto:)", target):
                continue
            checked += 1
            raw_path, _, fragment = target.partition("#")
            dest = (md.parent / unquote(raw_path)).resolve() if raw_path else md
            if not dest.exists():
                broken += 1
                fail(f"{rel(md)} -> {target} (file not found)")
            elif fragment and dest.suffix == ".md" and fragment not in anchors_of(dest):
                broken += 1
                fail(f"{rel(md)} -> {target} (no such heading)")
    if broken == 0:
        ok(f"{checked} relative links and anchors resolve")


# --------------------------------------------------------------------------- 2. counts


def check_counts() -> dict:
    print("\n== 2. Card counts: data vs documentation ==")
    topic = load_jsonl(DATA / "topic_cards.jsonl")
    action = load_jsonl(DATA / "action_cards.jsonl")
    aids = json.loads(read(DATA / "player_aids.json"))
    n = {
        "topic": len(topic),
        "action": len(action),
        "deck": len(topic) + len(action),
        "tier2": len(load_jsonl(DATA / "tier2_diagnostic_cards.jsonl")),
        "tier3_nothing": len(load_jsonl(DATA / "tier3_nothing_set_cards.jsonl")),
        "tier3_probes": len(load_jsonl(DATA / "tier3_curated_probes.jsonl")),
        "aids": len(aids["player_aids"]),
        "wild": len(aids["wild_cards"]),
    }

    # Internal consistency of the card IDs.
    if sorted(int(c["id"]) for c in topic) == list(range(1, len(topic) + 1)):
        ok(f"topic card IDs run 1..{len(topic)} with no gaps or duplicates")
    else:
        fail("topic card IDs are not a contiguous 1..N sequence")
    if [c["id"] for c in action] == [f"A{i:02d}" for i in range(1, len(action) + 1)]:
        ok(f"action card IDs run A01..A{len(action):02d} in order")
    else:
        fail("action card IDs are not a contiguous A01..AN sequence")

    # (file, pattern capturing the number, key in n). A pattern that no longer matches is a
    # warning (the sentence was reworded), a wrong number is a failure.
    readme, changelog = PKG / "README.md", PKG / "CHANGELOG.md"
    claims = [
        (readme, r"(\d+)-card structured", "deck"),
        (readme, r"All (\d+) topic cards", "topic"),
        (readme, r"All (\d+) `Suit 5`", "action"),
        (readme, r"(\d+) cards \(Suits 1–5\)", "deck"),
        (readme, r"(\d+) Pocket Player Aids", "aids"),
        (readme, r"(\d+) blank Wild", "wild"),
        (readme, r"tier2_diagnostic_cards\.jsonl`\]\([^)]*\) \((\d+) cards\)", "tier2"),
        (readme, r"tier3_nothing_set_cards\.jsonl`\]\([^)]*\) \((\d+) cards\)", "tier3_nothing"),
        (readme, r"tier3_curated_probes\.jsonl`\]\([^)]*\) \((\d+) probes\)", "tier3_probes"),
        (changelog, r"(\d+)-card deck PDF", "deck"),
        (changelog, r"all (\d+) Topic Cards", "topic"),
        (changelog, r"(\d+) Action/Interrupt Cards", "action"),
        (changelog, r"(\d+) diagnostic cards", "tier2"),
        (changelog, r"(\d+) Nothing Set cards", "tier3_nothing"),
        (changelog, r"(\d+) curated probes", "tier3_probes"),
    ]
    matched = 0
    for path, pattern, key in claims:
        found = re.search(pattern, read(path))
        if not found:
            warn(f"{rel(path)}: could not find the sentence for '{key}' (pattern {pattern!r}); was it reworded?")
        elif int(found.group(1)) != n[key]:
            fail(f"{rel(path)} says {found.group(1)} for '{key}' but the data has {n[key]}")
        else:
            matched += 1
    if matched == len(claims):
        ok(f"all {len(claims)} documented counts match the data (deck={n['deck']}: {n['topic']} topic + {n['action']} action)")
    return {"topic": topic, "action": action, "aids": aids}


# --------------------------------------------------------------------------- 3. versions


def check_versions() -> None:
    print("\n== 3. Version consistency ==")
    sources: dict[str, str | None] = {}

    cff = re.search(r'^version:\s*"?([\d.]+)"?', read(ROOT / "CITATION.cff"), flags=re.M)
    sources["CITATION.cff"] = cff.group(1) if cff else None
    sources["data/table_rules.json"] = json.loads(read(DATA / "table_rules.json")).get("version")
    released = re.search(r"^## \[(\d+\.\d+\.\d+)\]", read(PKG / "CHANGELOG.md"), flags=re.M)
    sources["CHANGELOG.md (latest release)"] = released.group(1) if released else None
    badge = re.search(r"Release-v([\d.]+)-", read(PKG / "README.md"))
    sources["README.md badge"] = badge.group(1) if badge else None
    spec = re.search(r"\(`v(\d+\.\d+\.\d+)`", read(PKG / "docs" / "mask-obscura-spec.md"))
    sources["docs/mask-obscura-spec.md"] = spec.group(1) if spec else None

    missing = [name for name, value in sources.items() if not value]
    for name in missing:
        warn(f"no version found in {name}")
    values = {v for v in sources.values() if v}
    found_count = len(sources) - len(missing)
    if len(values) == 1:
        ok(f"all {found_count} version references agree: {values.pop()}")
    elif values:
        fail("version mismatch: " + ", ".join(f"{name}={value}" for name, value in sources.items()))


# --------------------------------------------------------------------------- 4. deck PDF


def check_deck(cards: dict) -> None:
    print("\n== 4. Deck PDF contains every card ==")
    if not DECK.exists():
        fail(f"{rel(DECK)} not found")
        return
    if not shutil.which("pdftotext"):
        warn("pdftotext not installed; skipping the PDF check (part of poppler-utils)")
        return
    # -raw keeps each card's text together; the default layout mode interleaves side-by-side cards.
    text = subprocess.run(
        ["pdftotext", "-raw", str(DECK), "-"], capture_output=True, text=True, errors="replace", check=True
    ).stdout
    haystack = norm(text)

    missing = [f"topic {c['id']}" for c in cards["topic"] if norm(c["text"]) not in haystack]
    missing += [f"action {c['id']}" for c in cards["action"] if norm(c["title"]) not in haystack or norm(c["text"]) not in haystack]
    for group in ("player_aids", "wild_cards"):
        missing += [f"{group} {c['id']}" for c in cards["aids"][group] if not re.search(rf"\b{re.escape(c['id'])}\b", text)]

    total = len(cards["topic"]) + len(cards["action"])
    if missing:
        fail(f"{len(missing)} item(s) from the data not found in the PDF: {', '.join(missing[:12])}" + (" ..." if len(missing) > 12 else ""))
    else:
        ok(f"all {total} cards, {len(cards['aids']['player_aids'])} player aids and {len(cards['aids']['wild_cards'])} wild cards found in the PDF")


# --------------------------------------------------------------------------- main


def main() -> int:
    if not PKG.is_dir():
        print(f"[FAIL] expected project folder not found: {PKG}")
        return 1
    check_links()
    cards = check_counts()
    check_versions()
    check_deck(cards)

    print()
    if RESULTS["fail"]:
        print(f"Sanity check FAILED: {RESULTS['fail']} failure(s), {RESULTS['warn']} warning(s).")
        return 1
    print(f"Sanity check passed ({RESULTS['warn']} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
