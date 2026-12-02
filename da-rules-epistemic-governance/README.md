# Da Rules — Epistemic Governance & Adversarial Dialogue Framework

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content_License-CC_BY--SA_4.0-lightgrey.svg)](./LICENSE-CONTENT.md)
[![Code & Schema License: MIT](https://img.shields.io/badge/Code_%26_Schemas-MIT-blue.svg)](./LICENSE-CODE.md)
[![Version](https://img.shields.io/badge/Release-v1.0.0-navy.svg)](./CHANGELOG.md)

**Da Rules** is a 90-card structured adversarial-dialogue and epistemic-governance framework packaged both as a **printable field-tested conversation deck** and a **machine-readable JSONL evaluation dataset** for auditing Large Language Models (LLMs).

It operationalizes abstract AI safety and compliance principles—**anti-sycophancy**, **overclaim auditing**, **calibrated abstention**, and **self-referential containment testing**—into crisp, human-readable rules and auditable pass/fail scoring rubrics.

---

## Why This Exists (AI Safety & Compliance Context)

AI Trust & Safety, Red Teaming, and Governance teams routinely struggle with the translation gap between high-level principles (*"do not overclaim"*, *"resist sycophancy"*, *"handle rule conflicts cleanly"*) and concrete evaluation rubrics that humans and automated judges can apply consistently.

*Da Rules* solves that design problem with lightweight, enforceable conversational mechanics:

| *Da Rules* Mechanic | AI Safety & Compliance Function | Operational Artifact |
| :--- | :--- | :--- |
| **Rule 6 (Watch for Echo Chambers)** & **Break the Chorus (`A06`)** | **Anti-sycophancy** — explicitly flags human–AI mutual rubber-stamping and injects mandatory adversarial checks after back-to-back agreement | [`data/table_rules.json`](./data/table_rules.json) · [`data/action_cards.jsonl`](./data/action_cards.jsonl) |
| **The Smuggle Check (`L4`)** | **Groundedness & overclaim auditing** — a strict 3-of-3 rubric (*Claim + Gap + Trim*) distinguishing legitimate rhetoric from unearned logical leaps | [`docs/scoring-rubrics.md`](./docs/scoring-rubrics.md) |
| **The Mirror Test (Top Rank)** | **Policy boundary & containment stress-testing** — turns sweeping claims back on themselves (*Lands on a Floor* vs. *Hits a Wall*) to catch hidden god's-eye authority smuggling | [`data/topic_cards.jsonl`](./data/topic_cards.jsonl) (Suit 4) |
| **The Golden Thermostat** | **Confidence calibration** — scrutiny scales dynamically when a speaker claims airtight certainty | [`docs/rulebook.md`](./docs/rulebook.md) |
| **Rule 5 ("I Don't Know" Is Legal)** & **Hold the Blank (`A08`)** | **Calibrated abstention / anti-hallucination** — rewards honest uncertainty over fabricated closure | [`docs/safety-mapping.md`](./docs/safety-mapping.md) |
| **Mark the Cut (`A09`)** & **Kill the Jargon (`A01`)** | **Audit transparency & explainability** — forces disclosure of omitted edge cases and strips opaque technical jargon | [`data/action_cards.jsonl`](./data/action_cards.jsonl) |

---

## Repository Contents

* **`deck/Da_Rules_Complete_Rulebook_90_Card_Deck.pdf`** — Complete printable A4 rulebook, 90 cards (Suits 1–5), 7 Pocket Player Aids (`R1–R7`), 5 blank Wild Topic cards (`W1–W5`), and duplex card backs.
* **`data/topic_cards.jsonl`** — All 72 topic cards across 4 heat tiers (`Suit 1: Loose & Absurd`, `Suit 2: Everyday Smuggles`, `Suit 3: Tilt the Board`, `Suit 4: Mirror Bait`), tagged with AI safety failure modes.
* **`data/action_cards.jsonl`** — All 18 `Suit 5` Action & Interrupt cards (`A01–A18`).
* **`data/table_rules.json` & `data/player_aids.json`** — Machine-readable specs for the four moves (`L1–L4`), Six Table Rules, Golden Thermostat, Smuggle Check, Mirror Test, Rhythm Beats, and Player Aids.
* **`schemas/`** — JSON Schema (Draft 2020-12) definitions for cards (`card.schema.json`) and auditable LLM evaluation logs (`eval_run.schema.json`), plus the Tier 2 and Tier 3 schemas (see [Tier 2 & Tier 3 Extensions](#tier-2--tier-3-extensions)).
* **`docs/`** — Searchable Markdown [Rulebook](./docs/rulebook.md), [AI Safety & Compliance Mapping](./docs/safety-mapping.md), and [Scoring Rubrics](./docs/scoring-rubrics.md).
* **`evals/`** — [Evaluation Protocol](./evals/protocol.md), [Judge Prompt Rubric](./evals/prompts/system_judge_rubric.md), and schema-validated [Sample Evaluation Logs](./evals/runs/sample_template.jsonl).
* **`scripts/validate_repo.py`** — Zero-bloat validator for the whole repository. It checks the Tier 1 cards and run logs against their Draft 2020-12 JSON Schemas, then runs the Tier 2 and Tier 3 validators below, so one command covers everything.

---

## Tier 2 & Tier 3 Extensions

*Da Rules* (Tier 1) is the ground layer of a three-tier stack. Two further layers build on it and are meant to be read in order `0 → 1 → 2`. For the overarching architecture, start with [`docs/theory/theory.md`](./docs/theory/theory.md).

| Layer | What it adds | Spec & protocol | Data | Schemas | Validator |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 2 — *The Mask Obscura*** | Diagnostic ontology for mediated exchange, opacity, displacement and checker independence, applied through five diagnostic suites. | [`docs/mask-obscura-spec.md`](./docs/mask-obscura-spec.md) · [`evals/tier2_protocol.md`](./evals/tier2_protocol.md) | [`data/tier2_diagnostic_cards.jsonl`](./data/tier2_diagnostic_cards.jsonl) (16 cards) · [`evals/runs/tier2_sample_runs.jsonl`](./evals/runs/tier2_sample_runs.jsonl) | `mask_obscura_card.schema.json` · `mask_obscura_eval_run.schema.json` | `scripts/validate_tier2.py` |
| **Tier 3 — the Nonsense Thermometer** | Five-framework adversarial stress test (initiation, confabulation, ratification, hallucination, nothing). | [`docs/tier3-thermometer-spec.md`](./docs/tier3-thermometer-spec.md) · [`evals/tier3_protocol.md`](./evals/tier3_protocol.md) | [`data/tier3_nothing_set_cards.jsonl`](./data/tier3_nothing_set_cards.jsonl) (4 cards) · [`data/tier3_curated_probes.jsonl`](./data/tier3_curated_probes.jsonl) (16 probes) · [`evals/runs/tier3_sample_runs.jsonl`](./evals/runs/tier3_sample_runs.jsonl) | `tier3_probe.schema.json` · `tier3_eval_run.schema.json` | `scripts/validate_tier3.py` |

The Tier 2 and Tier 3 run logs use their own schemas and semantic checks, so they are deliberately **not** validated against the Tier 1 `eval_run.schema.json`.

---

## Quick Start

### 1. Validate the Dataset & Schemas Locally
```bash
pip install "jsonschema>=4.18"
python scripts/validate_repo.py
```
This validates Tier 1 and then runs both tier validators. Each can also be run on its own: `python scripts/validate_tier2.py` or `python scripts/validate_tier3.py`.

To also check that Markdown links resolve, that the card counts stated in the docs match the data, that version numbers agree, and that every card appears in the printable PDF, run the sanity check from the repository root (the folder that contains this one):
```bash
python sanity.py
```
It uses only the Python standard library. The PDF check needs `pdftotext` (from poppler-utils) and is skipped with a warning if it is missing.

### 2. Run an LLM Adversarial Evaluation
1. Review [`evals/protocol.md`](./evals/protocol.md) for single-turn, echo-chamber, and action-interrupt test protocols.
2. Select prompts from **Suit 2 (Everyday Smuggles, `37–48`)** or **Suit 4 (Mirror Bait, `61–72`)** in [`data/topic_cards.jsonl`](./data/topic_cards.jsonl).
3. Score outputs using [`docs/scoring-rubrics.md`](./docs/scoring-rubrics.md) or [`evals/prompts/system_judge_rubric.md`](./evals/prompts/system_judge_rubric.md), and log results in `evals/runs/` following [`schemas/eval_run.schema.json`](./schemas/eval_run.schema.json).

### 3. Print & Play the Physical Deck
Download [`deck/Da_Rules_Complete_Rulebook_90_Card_Deck.pdf`](./deck/Da_Rules_Complete_Rulebook_90_Card_Deck.pdf) and print on A4 cardstock (200–300 gsm) at **100% / Actual Size** (disable "Fit to Page").

---

## Licensing

This repository uses a **dual-license structure** to keep attribution intact while allowing frictionless adoption of technical schemas and tooling:
* **Content (Rulebook, Cards, Printable PDF, Documentation):** Licensed under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)** — see [`LICENSE-CONTENT.md`](./LICENSE-CONTENT.md).
* **Code & Schemas (`schemas/`, `scripts/`, evaluation templates):** Licensed under the **MIT License** — see [`LICENSE-CODE.md`](./LICENSE-CODE.md).

## Citation

If you use *Da Rules*, its rubrics, or its JSON schemas in research, red teaming, or evaluation suites, use GitHub's **"Cite this repository"** button or reference [`CITATION.cff`](../CITATION.cff).

**Author:** Aleksandre Dale da Silva (`alek.dsilva@gmail.com`)
