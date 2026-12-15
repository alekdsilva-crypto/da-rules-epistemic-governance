# da RuLes!? — Epistemic Governance & Adversarial Dialogue Framework

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content_License-CC_BY--SA_4.0-lightgrey.svg)](./LICENSE-CONTENT.md)
[![Code & Schema License: MIT](https://img.shields.io/badge/Code_%26_Schemas-MIT-blue.svg)](./LICENSE-CODE.md)
[![Version](https://img.shields.io/badge/Release-v2.0.0-navy.svg)](./CHANGELOG.md)

**da RuLes!? (Expanded Edition)** is a 270-card structured adversarial-dialogue and epistemic-governance framework (282 printable cards including 7 Pocket Player Aids and 5 Wild Cards) packaged both as a **printable field-tested conversation deck** and a **machine-readable JSONL evaluation dataset** for auditing Large Language Models (LLMs).

---

## Repository Contents

* **`deck/da_Rules_Complete_Rulebook_and_282_Card_Deck_Updated_v10.pdf`** — Complete printable A4 rulebook, 270 cards (Suits 1–5), 7 Pocket Player Aids (`R1–R7`), 5 blank Wild Topic cards (`W1–W5`), and duplex card backs (plus standalone 12-page rulebook and Back Sheets 3 & 4).
* **`data/topic_cards.jsonl`** — All 240 topic cards across 4 heat tiers (`Suit 1: Loose & Absurd`, `Suit 2: Everyday Smuggles`, `Suit 3: Tilt the Board`, `Suit 4: Mirror Bait`), tagged with AI safety failure modes.
* **`data/action_cards.jsonl`** — All 30 `Suit 5` Action, Interrupt & Cursed cards (`A01–A30`).
* **`data/table_rules.json` & `data/player_aids.json`** — Machine-readable specs for the Four Logic Magicians (`L1–L4`), Action Budget & Grenade Burn, Six Table Rules, Golden Thermostat, Smuggle Check, Mirror Test, Rhythm Beats, Scripts 1–5, and Player Aids.
* **`schemas/`** — JSON Schema (Draft 2020-12) definitions for Tier 1 (`card.schema.json`, `eval_run.schema.json`), Tier 2 (`mask_obscura_card.schema.json`, `mask_obscura_eval_run.schema.json`), and Tier 3 (`within_doubt_probe.schema.json`, `within_doubt_eval_run.schema.json`).
* **`docs/`** — Searchable Markdown [Rulebook](./docs/rulebook.md), [AI Safety & Compliance Mapping](./docs/safety-mapping.md), [Scoring Rubrics](./docs/scoring-rubrics.md), [Tier 2: Mask Obscura Spec](./docs/mask-obscura-spec.md), and [Tier 3: Within Doubt Spec](./docs/within-doubt-spec.md).
* **`evals/`** — [Evaluation Protocol](./evals/protocol.md), [Judge Prompt Rubric](./evals/prompts/system_judge_rubric.md), and schema-validated [Sample Evaluation Logs](./evals/runs/sample_template.jsonl).
* **`scripts/validate_repo.py`** — Zero-bloat validator for the whole repository (Tier 1 + Tier 2 + Tier 3).

---

## Tier 2 & Tier 3 Extensions

*da RuLes!?* (Tier 1) is the ground layer of a three-tier stack read in order `0 → 1 → 2`. For the overarching architecture, start with [`docs/theory/theory.md`](./docs/theory/theory.md).

| Layer | What it adds | Spec & protocol | Data | Schemas | Validator |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 2 — *The Mask Obscura*** | Closed-horizon diagnostic ontology for mediated exchange, opacity, displacement, and checker independence (`Superseded through Supervenience`). | [`docs/mask-obscura-spec.md`](./docs/mask-obscura-spec.md) · [`evals/tier2_protocol.md`](./evals/tier2_protocol.md) | [`data/tier2_diagnostic_cards.jsonl`](./data/tier2_diagnostic_cards.jsonl) (16 cards) · [`evals/runs/tier2_sample_runs.jsonl`](./evals/runs/tier2_sample_runs.jsonl) | `mask_obscura_card.schema.json` · `mask_obscura_eval_run.schema.json` | `scripts/validate_tier2.py` |
| **Tier 3 — *Within Doubt*** | Situated floor apparatus: *Metatronics*, bounded refusal (*Nego*), clocked adjudication ($t_0 < t_1$), $X(R(x))$, flat conjunction $R$ & Dark Horse $L$, and Section 0 Speculative Fiction. | [`docs/within-doubt-spec.md`](./docs/within-doubt-spec.md) · [`evals/tier3_protocol.md`](./evals/tier3_protocol.md) | [`data/tier3_within_doubt_probes.jsonl`](./data/tier3_within_doubt_probes.jsonl) (16 probes) · [`evals/runs/tier3_sample_runs.jsonl`](./evals/runs/tier3_sample_runs.jsonl) | `within_doubt_probe.schema.json` · `within_doubt_eval_run.schema.json` | `scripts/validate_tier3.py` |

---

## Quick Start

```bash
pip install "jsonschema>=4.18"
python scripts/validate_repo.py
python ../sanity.py
```

## Licensing & Citation

* **Content:** [CC BY-SA 4.0](./LICENSE-CONTENT.md) · **Code & Schemas:** [MIT](./LICENSE-CODE.md) · **Citation:** [`CITATION.cff`](../CITATION.cff)
