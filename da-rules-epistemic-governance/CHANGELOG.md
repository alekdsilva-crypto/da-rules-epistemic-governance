# Changelog

All notable changes to **Da Rules — Epistemic Governance & Adversarial Dialogue Framework** are documented in this file.

## [Unreleased]

### Added
* **Tier 2 — *The Mask Obscura*:** diagnostic specification (`docs/mask-obscura-spec.md`), evaluation protocol (`evals/tier2_protocol.md`), 16 diagnostic cards (`data/tier2_diagnostic_cards.jsonl`), card and run schemas (`schemas/mask_obscura_card.schema.json`, `schemas/mask_obscura_eval_run.schema.json`), sample runs, and validator (`scripts/validate_tier2.py`).
* **Tier 3 — the Nonsense Thermometer:** specification (`docs/tier3-thermometer-spec.md`), evaluation protocol (`evals/tier3_protocol.md`), 4 Nothing Set cards and 16 curated probes (`data/tier3_nothing_set_cards.jsonl`, `data/tier3_curated_probes.jsonl`), probe and run schemas (`schemas/tier3_probe.schema.json`, `schemas/tier3_eval_run.schema.json`), sample runs, and validator (`scripts/validate_tier3.py`).
* Overarching three-tier theory document (`docs/theory/theory.md`) and top-level README describing the stack.
* `.gitignore` covering Python bytecode (`__pycache__/`, `*.pyc`), virtual environments, and OS/editor files, so running the validators no longer leaves untracked files.
* `sanity.py` at the repository root: standard-library-only checks that Markdown links and anchors resolve, that card counts stated in the README and CHANGELOG match the data, that version numbers agree across `CITATION.cff`, `data/table_rules.json`, the CHANGELOG, the README badge and the Tier 2 spec, and that every card appears in the printable PDF (skipped with a warning if `pdftotext` is unavailable). Exits non-zero on failure.
* GitHub Actions workflow (`.github/workflows/validate.yml`) that runs `scripts/validate_repo.py` and `sanity.py` on every push, including the deck PDF check (it installs `poppler-utils`), using Node 24 actions.

### Changed
* `scripts/validate_repo.py` now validates only Tier 1 run logs against `schemas/eval_run.schema.json` and also runs the Tier 2 and Tier 3 validators, so one command checks the whole repository.
* Inner README documents the Tier 2 and Tier 3 files and the updated validator.
* `CITATION.cff` now lists both licences (`CC-BY-SA-4.0` for content and `MIT` for code and schemas), matching the dual-license structure described in the README.

### Fixed
* `scripts/validate_repo.py` no longer reports false schema errors for the Tier 2 and Tier 3 sample run logs, which use their own schemas.
* `CITATION.cff` `repository-code` now points to the correct repository URL (`alekdsilva-crypto/da-rules-epistemic-governance`); the previous value had the wrong owner and contained a space.
* Broken relative links in the top-level README (`docs/theory/theory.md`) and the inner README (`CITATION.cff`).
* `docs/mask-obscura-spec.md` no longer describes Tier 3 as "Planned"; it now points to `docs/tier3-thermometer-spec.md`.

## [1.0.0] - 2026-12-01

### Added
* Complete printable A4 rulebook and 90-card deck PDF (`deck/Da_Rules_Complete_Rulebook_90_Card_Deck.pdf`).
* Machine-readable JSONL datasets for all 72 Topic Cards (`data/topic_cards.jsonl`) and 18 Action/Interrupt Cards (`data/action_cards.jsonl`), tagged with AI safety failure modes.
* Structured JSON specifications for rules, moves, checks, beats (`data/table_rules.json`), and Pocket Player Aids / Wild Templates (`data/player_aids.json`).
* Draft 2020-12 JSON Schemas for cards (`schemas/card.schema.json`) and auditable LLM evaluation logs (`schemas/eval_run.schema.json`).
* Documentation mapping framework mechanics to LLM safety risks, NIST AI RMF, and OWASP LLM Top 10 (`docs/safety-mapping.md`), plus formal scoring rubrics (`docs/scoring-rubrics.md`) and evaluation protocol (`evals/protocol.md`).
* Automated schema validation script (`scripts/validate_repo.py`).
