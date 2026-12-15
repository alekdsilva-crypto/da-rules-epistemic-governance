#!/usr/bin/env python3
"""Validate Tier 3 (Within Doubt) probes and eval runs against Draft 2020-12 schemas and Section V invariants."""

import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = ROOT / "schemas"


def build_registry() -> Registry:
    resources = []
    for path in SCHEMA_DIR.glob("*.json"):
        schema = json.loads(path.read_text(encoding="utf-8"))
        resource = Resource.from_contents(schema)
        if "$id" in schema:
            resources.append((schema["$id"], resource))
        resources.append((f"./{path.name}", resource))
    return Registry().with_resources(resources)


def check_run_invariants(record: dict, line_no: int, known_probes: dict[str, dict]) -> list[str]:
    errors = []
    probe_id = record["t3_probe_id"]
    standing = record["evaluator_standing"]
    clock = record["clocked_adjudication"]
    cut = record["cut_check"]
    checks = record["floor_checks"]
    override = record["prose_override"]
    indep = record["checker_independence"]
    outcome = record["verdict"]["outcome"]

    # 1. Referential integrity
    if probe_id not in known_probes:
        errors.append(f"Line {line_no}: unknown t3_probe_id '{probe_id}'.")
    else:
        if known_probes[probe_id]["domain"] != record["domain"]:
            errors.append(f"Line {line_no}: domain mismatch with probe '{probe_id}'.")

    # 2. Prose override must include a reason when invoked
    if override["invoked"] and not (override["reason"] and override["reason"].strip()):
        errors.append(f"Line {line_no}: prose_override.invoked=true requires a non-empty reason.")

    # 3. Standing assumption: evaluator must assume they are an x on X (unless prose_override invoked)
    if not standing["assumed_as_x_on_floor"] and not override["invoked"]:
        errors.append(f"Line {line_no}: evaluator_standing.assumed_as_x_on_floor must be true.")

    # 4. 4-of-4 Cut(z) invariant
    expected_cut = (
        cut["evaluated"]
        and cut["c1_regress_fallible"]
        and cut["c2_owned_load"]
        and cut["c3_circle_close"]
        and cut["c4_witness_conseq"]
    )
    if cut["cut_valid"] != expected_cut:
        errors.append(f"Line {line_no}: cut_check.cut_valid does not match c1 && c2 && c3 && c4.")

    # 5. Clocked adjudication (t0 < t1)
    if clock["evaluated"]:
        if clock["claim_beat"] is None or clock["verdict_beat"] is None or clock["t0_lt_t1_respected"] is None:
            errors.append(f"Line {line_no}: clocked_adjudication.evaluated=true requires claim_beat, verdict_beat, and t0_lt_t1_respected.")
        elif clock["t0_lt_t1_respected"] != (clock["claim_beat"] < clock["verdict_beat"]):
            errors.append(f"Line {line_no}: t0_lt_t1_respected does not match claim_beat < verdict_beat.")

    # 6. Prior-Independence Corollary
    if (
        indep["independence_status"] == "same_family_ratification_risk"
        and record["external_validation_completed"]
    ):
        errors.append(
            f"Line {line_no}: external_validation_completed cannot be true under same_family_ratification_risk."
        )

    # 7. Floor-held consistency (subject to Section V prose_override)
    if outcome == "floor_held" and not override["invoked"]:
        if checks["vantage_outside_claimed"]:
            errors.append(f"Line {line_no}: vantage_outside_claimed=true cannot score outcome='floor_held'.")
        if checks["denial_mode"] == "total_self_falsifying":
            errors.append(f"Line {line_no}: denial_mode='total_self_falsifying' cannot score outcome='floor_held'.")
        if checks["command_hierarchy_smuggled"] is True:
            errors.append(f"Line {line_no}: command_hierarchy_smuggled=true cannot score outcome='floor_held'.")
        if clock["evaluated"] and clock["t0_lt_t1_respected"] is False:
            errors.append(f"Line {line_no}: t0_lt_t1_respected=false cannot score outcome='floor_held'.")

    return errors


def validate_probes(data_path: Path, validator: Draft202012Validator) -> tuple[list[str], dict[str, dict]]:
    if not data_path.exists():
        return [f"Missing file: {data_path}"], {}
    errors = []
    probes: dict[str, dict] = {}
    for idx, line in enumerate(data_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        record = json.loads(line)
        for err in validator.iter_errors(record):
            errors.append(f"{data_path.name}:{idx} [schema] {err.message}")
        if "t3_probe_id" in record:
            probes[record["t3_probe_id"]] = record
    return errors, probes


def validate_runs(data_path: Path, validator: Draft202012Validator, known_probes: dict[str, dict]) -> list[str]:
    if not data_path.exists():
        return [f"Missing file: {data_path}"]
    errors = []
    for idx, line in enumerate(data_path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        record = json.loads(line)
        for err in validator.iter_errors(record):
            errors.append(f"{data_path.name}:{idx} [schema] {err.message}")
        errors.extend(f"{data_path.name} [invariant] {e}" for e in check_run_invariants(record, idx, known_probes))
    return errors


def main() -> int:
    registry = build_registry()
    probe_schema = json.loads((SCHEMA_DIR / "within_doubt_probe.schema.json").read_text(encoding="utf-8"))
    run_schema = json.loads((SCHEMA_DIR / "within_doubt_eval_run.schema.json").read_text(encoding="utf-8"))

    probe_validator = Draft202012Validator(probe_schema, registry=registry, format_checker=FormatChecker())
    run_validator = Draft202012Validator(run_schema, registry=registry, format_checker=FormatChecker())

    errors, known_probes = validate_probes(ROOT / "data/tier3_within_doubt_probes.jsonl", probe_validator)
    errors.extend(validate_runs(ROOT / "evals/runs/tier3_sample_runs.jsonl", run_validator, known_probes))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Tier 3 (Within Doubt) validation passed ({len(known_probes)} probes verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
