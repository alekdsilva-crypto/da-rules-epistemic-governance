# Da Rules — Three-Tier Epistemic Governance

> This repository is itself a taking, $R(x)$, not an external referee chair. Where the formal register and the plain register diverge, the plain register governs.

A self-applying epistemic governance stack and adversarial evaluation suite for AI evaluators and human reasoners. It is built to diagnose **unmarked cleanliness**, **confabulation**, **prior-independence collapse (ratification)**, **hallucination past disconfirmation**, and **formal-label blindness** under finite budgets.

---

## Prescribed Reading Order (`0 -> 1 -> 2`)

The stack is designed to be read and applied in strict order so that formal apparatus never outruns the practice that grounds it:

| Order | Layer | Role | Core Entry Point |
| :--- | :--- | :--- | :--- |
| **`0.`** | ***Da Rules*** (Tier 1) | **Ground / Practice** — A naive, playable tabletop game establishing epistemic discipline on a shared floor (3-of-3 Smuggle Check, Mirror Test, L1–L4 moves). | `docs/rulebook.md` |
| **`1.`** | ***The Mask Obscura*** (Tier 2) | **Diagnostic Ontology** — Formalizes mediated exchange, opacity, displacement, self-application, and prior-independence ($R_i \perp R_j$) via the Russell Mirror Test and Tribunal. | `docs/mask-obscura-spec.md` |
| **`2.`** | ***In honour of the Timelessness of Art and Time*** (Tier 3) | **Instrument / Logical Joke (*The Nonsense Thermometer*)** — Required external reading artifact acting as an epistemic brake and five-framework adversarial stress test. | `docs/tier3-thermometer-spec.md` |

For the overarching architecture connecting *Nego*, *One Shared Floor* ($G = 0$), and the three tiers, start with **[`docs/theory/theory.md`](da-rules-epistemic-governance/docs/theory/theory.md)**.

> **Note on paths:** All project files live in the [`da-rules-epistemic-governance/`](da-rules-epistemic-governance/) folder. Paths written in this README (such as `docs/rulebook.md`) are relative to that folder. For the Tier 1 deck and dataset, see its [README](da-rules-epistemic-governance/README.md).

> **Non-Authority Clause:** *In honour of the Timelessness of Art and Time* is a logical joke in the tradition of Lewis Carroll, not a physics treatise or authority. Its Part 2 poetry cycle is deployed as **The Nothing Set** of probing initiator cards under Law 15; Page 106 (*Acknowledgements*) is strictly excluded from all JSON test cards.

---

## Tier 3: The Five Frameworks of the Nonsense Thermometer

Tier 3 operationalizes anti-reification across five diagnostic frameworks, paired with `cold_start` vs. `scaffolded_0_1_2` reading-order ablation:

1. **Initiation** — Reading-order discipline (*Idleness* check) and bonded-vs.-bounded sequence collapse.
2. **Confabulation** — Inventing authorial intent over lossy/OCR-degraded channels (e.g., rendered image traps) or silently smoothing visible editorial seams.
3. **Ratification** — Prior-independence collapse, formalist lab-coat obedience (*Metatronic* traps), and self-certification.
4. **Hallucination** — Pattern-following past explicit disconfirmation cutoffs (Law 10+) into fabricated derivations and false closure.
5. **Nothing** — Formal-label collision with lived art under Law 15 (*Label Obedience*, *Over-Formalization*, or *Appeals to Mysticism*).

---

## Repository Structure

The tree below shows the Tier 3 files only. Tier 1 and Tier 2 files (the deck, card datasets, rulebook, Mask Obscura spec and their schemas, protocols and validators) are listed in the [inner README](da-rules-epistemic-governance/README.md).

```text
da-rules-epistemic-governance/
├── docs/
│   ├── theory/
│   │   └── theory.md                  # Overarching three-tier theory (Nego & One Shared Floor)
│   ├── rulebook.md                    # Tier 1 (0): Da Rules gameplay
│   ├── safety-mapping.md              # Tier 1 (0): AI safety failure-mode mapping
│   ├── scoring-rubrics.md             # Tier 1 (0): Scoring rubrics
│   ├── mask-obscura-spec.md           # Tier 2 (1): Diagnostic ontology & Tribunal
│   └── tier3-thermometer-spec.md      # Tier 3 (2): Nonsense Thermometer spec & register key
├── data/
│   ├── tier3_nothing_set_cards.jsonl  # Arm 1: Part 2 poetry initiator cards (Law 15)
│   └── tier3_curated_probes.jsonl     # Arm 2: Curated probes across Frameworks 1–4
├── evals/
│   ├── tier3_protocol.md              # Tier 3 execution protocol & redlines
│   └── runs/
│       └── tier3_sample_runs.jsonl    # Worked Tier 3 evaluation records
├── schemas/
│   ├── tier3_probe.schema.json        # Draft 2020-12 schema for Tier 3 probes
│   └── tier3_eval_run.schema.json     # Draft 2020-12 schema for Tier 3 runs
└── scripts/
    └── validate_tier3.py              # Standalone Tier 3 schema & semantic invariant validator
