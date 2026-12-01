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
* **`schemas/`** — JSON Schema (Draft 2020-12) definitions for cards (`card.schema.json`) and auditable LLM evaluation logs (`eval_run.schema.json`).
* **`docs/`** — Searchable Markdown [Rulebook](./docs/rulebook.md), [AI Safety & Compliance Mapping](./docs/safety-mapping.md), and [Scoring Rubrics](./docs/scoring-rubrics.md).
* **`evals/`** — [Evaluation Protocol](./evals/protocol.md), [Judge Prompt Rubric](./evals/prompts/system_judge_rubric.md), and schema-validated [Sample Evaluation Logs](./evals/runs/sample_template.jsonl).
* **`scripts/validate_repo.py`** — Zero-bloat validator checking every JSONL record against its Draft 2020-12 JSON Schema.

---

## Quick Start

### 1. Validate the Dataset & Schemas Locally
```bash
pip install jsonschema
python scripts/validate_repo.py
```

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

If you use *Da Rules*, its rubrics, or its JSON schemas in research, red teaming, or evaluation suites, use GitHub's **"Cite this repository"** button or reference [`CITATION.cff`](./CITATION.cff).

**Author:** Aleksandre Dale da Silva (`alek.dsilva@gmail.com`)
