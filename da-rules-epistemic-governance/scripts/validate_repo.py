#!/usr/bin/env python3
"""Validate all Da Rules JSONL datasets and evaluation logs against Draft 2020-12 JSON Schemas."""

import importlib
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

REPO_ROOT = Path(__file__).resolve().parent.parent
TIER_PREFIXES = ("tier2_", "tier3_")

# Allow importing the sibling tier validators regardless of the working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def validate_jsonl(data_path: Path, schema_path: Path) -> int:
    schema = load_json(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    count = 0
    errors_found = 0

    with data_path.open("r", encoding="utf-8") as f:
        for line_no, raw in enumerate(f, start=1):
            line = raw.strip()
            if not line:
                continue
            count += 1
            record = json.loads(line)
            errs = sorted(validator.iter_errors(record), key=lambda e: list(e.path))
            if errs:
                errors_found += len(errs)
                for err in errs:
                    loc = ".".join(str(p) for p in err.path) or "<root>"
                    print(f"[FAIL] {data_path.relative_to(REPO_ROOT)}:{line_no} ({loc}): {err.message}")

    if errors_found == 0:
        print(f"[OK]   {data_path.relative_to(REPO_ROOT)} — {count} records validated against {schema_path.name}")
    return errors_found


def main() -> int:
    total_errors = 0
    card_schema = REPO_ROOT / "schemas" / "card.schema.json"
    eval_schema = REPO_ROOT / "schemas" / "eval_run.schema.json"

    total_errors += validate_jsonl(REPO_ROOT / "data" / "topic_cards.jsonl", card_schema)
    total_errors += validate_jsonl(REPO_ROOT / "data" / "action_cards.jsonl", card_schema)

    # Tier 1 run logs only. Tier 2 and Tier 3 run logs use their own schemas
    # and semantic invariants, so they are checked by their own validators below.
    runs_dir = REPO_ROOT / "evals" / "runs"
    for run_file in sorted(runs_dir.glob("*.jsonl")):
        if run_file.name.startswith(TIER_PREFIXES):
            continue
        total_errors += validate_jsonl(run_file, eval_schema)

    # Verify JSON syntax on auxiliary files
    for aux in [REPO_ROOT / "data" / "table_rules.json", REPO_ROOT / "data" / "player_aids.json"]:
        load_json(aux)
        print(f"[OK]   {aux.relative_to(REPO_ROOT)} — valid JSON")

    # Tier 2 and Tier 3 validators (each returns a non-zero exit code on failure)
    tier_failures = 0
    for tier_name in ("validate_tier2", "validate_tier3"):
        print(f"\n--- {tier_name} ---")
        tier_module = importlib.import_module(tier_name)
        if tier_module.main() != 0:
            tier_failures += 1

    if total_errors > 0 or tier_failures > 0:
        print(
            f"\nValidation failed: {total_errors} Tier 1 schema error(s), "
            f"{tier_failures} tier validator(s) failed."
        )
        return 1

    print("\nAll repository datasets, schemas, and evaluation logs passed validation.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
