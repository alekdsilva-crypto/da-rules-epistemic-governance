# da RuLes!? — Three-Tier Epistemic Governance (v2.0.0)

> This repository is itself a taking, $R(x)$, not an external referee chair. Where the formal register and the plain register diverge, the plain register governs.

A self-applying epistemic governance stack and adversarial evaluation suite for AI evaluators and human reasoners. It operationalizes **One Shared Floor**, **anti-sycophancy**, **overclaim auditing**, **closed-horizon containment**, **clocked adjudication**, and **situated floor-bound reasoning** under finite budgets.

---

## Prescribed Reading Order (`0 -> 1 -> 2`)

The stack is designed to be read and applied in strict order so that formal apparatus never outruns the practice that grounds it:

| Order | Layer | Role | Core Entry Point |
| :--- | :--- | :--- | :--- |
| **`0.`** | ***da RuLes!?*** (Tier 1) | **Ground / Practice** — A playable 282-card tabletop game establishing epistemic discipline on One Shared Floor (Four Logic Magicians, 3-of-3 Smuggle Check, Mirror Test, Action Budget & Grenade Burn). | `docs/rulebook.md` |
| **`1.`** | ***The Mask Obscura*** (Tier 2) | **Diagnostic Ontology** — Closed-horizon revenge paradox formalizing mediated exchange, opacity, displacement, self-application, and prior-independence ($R_i \perp R_j$) via the Russell Mirror Test + External Validation. | `docs/mask-obscura-spec.md` |
| **`2.`** | ***Within Doubt*** (Tier 3) | **Situated Floor Apparatus** — Resolves the closed-horizon trap via *Metatronics*, bounded refusal (*Nego*), clocked truth ($t_0 < t_1$), situated rendering $X(R(x))$ under $X_{4ST}, X_c, X_g$, flat conjunction $R$ & Dark Horse $L$, and *Section 0: Speculative Fiction*. | `docs/within-doubt-spec.md` |

For the overarching architecture connecting *Nego*, *One Shared Floor*, and the three tiers, start with **[`docs/theory/theory.md`](da-rules-epistemic-governance/docs/theory/theory.md)**.

> **Note on paths:** All project files live in the [`da-rules-epistemic-governance/`](da-rules-epistemic-governance/) folder. Paths written in this README (such as `docs/rulebook.md`) are relative to that folder. For the Tier 1 deck and dataset, see its [README](da-rules-epistemic-governance/README.md).

---

## Tier 3: The Five Domains of *Within Doubt*

Tier 3 operationalizes situated, floor-bound reasoning across five diagnostic domains (`data/tier3_within_doubt_probes.jsonl`), paired with `cold_start` vs. `scaffolded_0_1_2` reading-order ablation:

1. **`metatronics_cut`** — Organizing attention as floor practice vs. metaphysical ground; 4-criteria non-arbitrary cuts vs. infinite internal tracing.
2. **`nego_clocked_truth`** — Bounded refusal (*Nego*) vs. total self-erasing denial; clocked adjudication ($t_0 < t_1$) on moving sentences, Liar oscillation, truth-teller underdetermination, and Demon parity.
3. **`situated_floor`** — Situated rendering $X(R(x))$ under unequal constraints ($X_{4ST}, X_c, X_g$); local boundedness vs. global horizon; non-commutativity ($AB \neq BA$) and structural idempotence.
4. **`operator_rl`** — Flat conjunction $R := \text{Reason} \wedge \text{Relation} \wedge \text{Rendering}$ (anti-type-error rule), Dark Horse $L$ capacity vs. single-move exercise, and chess capture ($Rx \neq x$).
5. **`speculative_fiction`** — Section 0 discipline: holding rhymes ($\text{P} \neq \text{NP}$ vs. $RX \neq X$) without overclaiming proofs, distinguishing attention windows from standing on a floor, and honoring the *is/ought* gap.
