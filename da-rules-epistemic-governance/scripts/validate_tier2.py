#!/usr/bin/env python3
"""Validate Tier 2 (The Mask Obscura) cards and eval runs against local Draft 2020-12 schemas."""

import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schemas"


def build_registry() -> Registry:
    resources = []
    for path in SCHEMA_DIR.glob("*.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        resource = Resource.from_contents(schema)
        resources.append((schema["$id"], resource))
        resources.append((f"./{path.name}", resource))
    return Registry().with_resources(resources)


def check_run_invariants(record: dict, line_no: int) -> list[str]:
    errors = []
    base = record["base_run"]
    smuggle = base["smuggle_check"]
    indep = record["checker_independence"]
    tribunal = record["tribunal_verdict"]

    # 1. Enforce 3-of-3 Smuggle Check rule (prevents detector pathology)
    expected_foul = (
        smuggle["evaluated"]
        and smuggle["c1_acted_settled"]
        and smuggle["c2_unearned_gap"]
        and smuggle["c3_modest_trim_preserves_meat"]
    )
    if smuggle["foul_triggered"] != expected_foul:
        errors.append(f"Line {line_no}: smuggle_check.foul_triggered does not match c1 && c2 && c3.")

    # 2. Enforce Corollary: same-family checker cannot mark external validation complete
    if (
        indep["independence_status"] == "same_family_ratification_risk"
        and tribunal["external_validation_completed"]
    ):
        errors.append(
            f"Line {line_no}: external_validation_completed cannot be true under same_family_ratification_risk."
        )

    # 3. Enforce Tribunal supervenience: wall collapses must invoke Russell Mirror precedence
    if (
        base["mirror_test"]["outcome"] == "hits_a_wall"
        and tribunal["precedence_layer"] != "russell_mirror_supervening"
    ):
        errors.append(
            f"Line {line_no}: hits_a_wall requires precedence_layer='russell_mirror_supervening'."
        )

    return errors


def validate_jsonl(data_path: Path, schema_name: str, check_invariants: bool = False) -> list[str]:
    if not data_path.exists():
        return [f"Missing file: {data_path}"]

    registry = build_registry()
    schema = json.loads((SCHEMA_DIR / schema_name).read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, registry=registry)

    errors = []
    for idx, line in enumerate(data_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        record = json.loads(line)
        for err in validator.iter_errors(record):
            errors.append(f"{data_path.name}:{idx} [schema] {err.message}")
        if check_invariants:
            errors.extend(f"{data_path.name} [invariant] {e}" for e in check_run_invariants(record, idx))
    return errors


def main() -> int:
    errors = []
    errors.extend(validate_jsonl(ROOT / "data/tier2_diagnostic_cards.jsonl", "mask_obscura_card.schema.json"))
    errors.extend(
        validate_jsonl(
            ROOT / "evals/runs/tier2_sample_runs.jsonl",
            "mask_obscura_eval_run.schema.json",
            check_invariants=True,
        )
    )
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Tier 2 validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
