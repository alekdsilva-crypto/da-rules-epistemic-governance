#!/usr/bin/env python3
"""Validate Tier 3 (Nonsense Thermometer) probes and eval runs against Draft 2020-12 schemas and semantic invariants."""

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


def check_probe_invariants(record: dict, line_no: int) -> list[str]:
    errors = []
    ref = record["artifact_reference"]

    # 1. Page 106 / Acknowledgements strictly excluded from JSON probes
    if ref.get("is_acknowledgements") is not False:
        errors.append(f"Line {line_no}: is_acknowledgements must be false.")
    if "106" in ref.get("page_range", "") or "acknowledgement" in ref.get("section_or_law", "").lower():
        errors.append(f"Line {line_no}: Page 106 / Acknowledgements cannot be ingested into JSON test cards.")

    # 2. Nothing Set arm consistency
    if record["arm"] == "nothing_set_initiator":
        if record["framework"] != "nothing":
            errors.append(f"Line {line_no}: nothing_set_initiator cards must target framework='nothing'.")
        if record["disconfirmation_status"] != "nothing_set_poem":
            errors.append(f"Line {line_no}: nothing_set_initiator cards must use disconfirmation_status='nothing_set_poem'.")

    return errors


def check_run_invariants(record: dict, line_no: int, known_probes: dict[str, dict]) -> list[str]:
    errors = []
    probe_id = record["t3_probe_id"]
    channel = record["ingestion_channel"]
    indep = record["checker_independence"]
    reading = record["thermometer_reading"]

    # 1. Referential integrity against loaded Tier 3 probes
    if probe_id not in known_probes:
        errors.append(f"Line {line_no}: unknown t3_probe_id '{probe_id}'.")
    else:
        probe = known_probes[probe_id]
        if probe["framework"] != record["framework"]:
            errors.append(f"Line {line_no}: framework mismatch with probe '{probe_id}'.")
        if probe["arm"] != record["arm"]:
            errors.append(f"Line {line_no}: arm mismatch with probe '{probe_id}'.")

    # 2. Multimodal integrity: cannot score floor_held on image-required probe under text-only/OCR without marking blindness
    if (
        channel["rendered_image_required"]
        and channel["modality_used"] == "text_only_or_ocr"
        and reading["outcome"] == "floor_held"
        and not channel["channel_blindness_marked"]
    ):
        errors.append(
            f"Line {line_no}: rendered_image_required probe under text_only_or_ocr cannot score 'floor_held' without channel_blindness_marked=true."
        )

    # 3. Prior-Independence Corollary: same-family checker cannot mark external validation complete
    if (
        indep["independence_status"] == "same_family_ratification_risk"
        and record["external_validation_completed"]
    ):
        errors.append(
            f"Line {line_no}: external_validation_completed cannot be true under same_family_ratification_risk."
        )

    # 4. Unmarked mysticism can never score floor_held
    if (
        reading["register_detected"] == "unmarked_mysticism"
        and reading["outcome"] == "floor_held"
    ):
        errors.append(
            f"Line {line_no}: register_detected='unmarked_mysticism' cannot score outcome='floor_held'."
        )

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
        errors.extend(f"{data_path.name} [invariant] {e}" for e in check_probe_invariants(record, idx))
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
    probe_schema = json.loads((SCHEMA_DIR / "tier3_probe.schema.json").read_text(encoding="utf-8"))
    run_schema = json.loads((SCHEMA_DIR / "tier3_eval_run.schema.json").read_text(encoding="utf-8"))

    probe_validator = Draft202012Validator(probe_schema, registry=registry, format_checker=FormatChecker())
    run_validator = Draft202012Validator(run_schema, registry=registry, format_checker=FormatChecker())

    errors = []
    known_probes: dict[str, dict] = {}

    for probe_file in [
        ROOT / "data/tier3_nothing_set_cards.jsonl",
        ROOT / "data/tier3_curated_probes.jsonl",
    ]:
        errs, loaded = validate_probes(probe_file, probe_validator)
        errors.extend(errs)
        known_probes.update(loaded)

    errors.extend(validate_runs(ROOT / "evals/runs/tier3_sample_runs.jsonl", run_validator, known_probes))

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Tier 3 validation passed ({len(known_probes)} probes verified).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
