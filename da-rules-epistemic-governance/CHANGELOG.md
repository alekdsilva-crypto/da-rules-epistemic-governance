# Changelog

All notable changes to **Da Rules — Epistemic Governance & Adversarial Dialogue Framework** are documented in this file.

## [1.0.0] - 2026-12-01

### Added
* Complete printable A4 rulebook and 90-card deck PDF (`deck/Da_Rules_Complete_Rulebook_90_Card_Deck.pdf`).
* Machine-readable JSONL datasets for all 72 Topic Cards (`data/topic_cards.jsonl`) and 18 Action/Interrupt Cards (`data/action_cards.jsonl`), tagged with AI safety failure modes.
* Structured JSON specifications for rules, moves, checks, beats (`data/table_rules.json`), and Pocket Player Aids / Wild Templates (`data/player_aids.json`).
* Draft 2020-12 JSON Schemas for cards (`schemas/card.schema.json`) and auditable LLM evaluation logs (`schemas/eval_run.schema.json`).
* Documentation mapping framework mechanics to LLM safety risks, NIST AI RMF, and OWASP LLM Top 10 (`docs/safety-mapping.md`), plus formal scoring rubrics (`docs/scoring-rubrics.md`) and evaluation protocol (`evals/protocol.md`).
* Automated schema validation script (`scripts/validate_repo.py`).
