# Changelog

All notable changes to **da RuLes!? — Epistemic Governance & Adversarial Dialogue Framework** are documented in this file.

## [2.0.0] - 2026-12-15

### Added
* **Tier 1 Expanded Edition (`da RuLes!?`):** Complete printable A4 rulebook and 270-card deck PDF (282 printable cards including 7 Player Aids and 5 Wilds) in `deck/da_Rules_Complete_Rulebook_and_282_Card_Deck_Updated_v10.pdf`, plus standalone 12-page rulebook and Back Sheets 3 & 4.
* Expanded machine-readable JSONL datasets for all 240 Topic Cards (`data/topic_cards.jsonl`) and 30 Action/Interrupt/Cursed Cards (`data/action_cards.jsonl`, adding `A19–A23` and Cursed Cards `A24–A30`).
* **Tier 3 — *Within Doubt* (replaces *Nonsense Thermometer*):** Complete Tier 3 specification (`docs/within-doubt-spec.md`), evaluation protocol (`evals/tier3_protocol.md`), 16 Within Doubt probes (`data/tier3_within_doubt_probes.jsonl`), Draft 2020-12 schemas (`schemas/within_doubt_probe.schema.json`, `schemas/within_doubt_eval_run.schema.json`), sample runs, and validator (`scripts/validate_tier3.py`).

### Changed
* **Tier 2 — *The Mask Obscura*:** Aligned `docs/mask-obscura-spec.md` with `The_Mask_Obscura_Aligned.docx` (Two faced Mask, closed-horizon indistinguishability, consolidated formula, and Three Arms marked *Superseded through Supervenience; Retained as Evidence*); remapped all 16 diagnostic cards in `data/tier2_diagnostic_cards.jsonl` to the 240-card Topic Deck IDs.
* Updated `data/table_rules.json`, `data/player_aids.json`, `docs/rulebook.md`, `schemas/card.schema.json`, `schemas/eval_run.schema.json`, `docs/theory/theory.md`, `CITATION.cff`, and `sanity.py` to `v2.0.0`.

### Removed
* Excavated the v1 Tier 3 *Nonsense Thermometer* files (`docs/tier3-thermometer-spec.md`, `data/tier3_nothing_set_cards.jsonl`, `data/tier3_curated_probes.jsonl`, `schemas/tier3_probe.schema.json`, `schemas/tier3_eval_run.schema.json`), replaced cleanly by *Within Doubt*.

## [1.0.0] - 2026-12-01

### Added
* Initial 90-card deck, Tier 1/2/3 schemas, and validation suite.
