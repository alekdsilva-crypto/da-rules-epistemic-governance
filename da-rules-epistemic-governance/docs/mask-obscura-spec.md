# The Mask Obscura — Tier 2 Diagnostic Specification

> *"Quis custodiet ipsos custodes?"*  
> A reductio in its most distilled form: to prove it false is to prove it true, because the disproof is an act of reason, and every act of reason instantiates it. There is no exit that is not the entrance.

## 0. Architectural Position (Three-Tier Stack)

This specification defines **Tier 2** of a three-tier epistemic governance architecture:

1. **Tier 1 (Ground) — *Da Rules* (`v1.0.0`, Immutable):** The naive, playable conversation game establishing L1–L4 moves, the 3-of-3 Smuggle Check, the Mirror Test, and *One Shared Floor*.
2. **Tier 2 (Diagnostic) — *The Mask Obscura* (This Spec):** The formal diagnostic ontology and evaluation framework modeling mediated exchange, present opacity, error displacement, and checker independence.
3. **Tier 3 (Instrument) — *"In honour of the Timelessness of Art and Time."* (Specified in [`tier3-thermometer-spec.md`](./tier3-thermometer-spec.md)):** The measuring instrument (*nonsense thermometer* / *logical joke*) calibrated against Tier 2 failure modes without smuggling in an external truth predicate.

---

## 1. Ontology — The Three Readings

*The Mask Obscura* carries **three load-bearing readings**, indexed to position, with the third reading operating as a **two-handed boundary**:

1. **The Obscure Mask (Identity Reading):** Opaque, terminal, no further in—the reasoner who declines to infer a face from the surface.
2. **The Mask that Obscures (Content Reading):** Covering, hiding-from—the reasoner who treats their rendering of the other as the other.
3. **The Two-Handed Mask (Boundary Reading):**
   * **First Hand — The Mask that is the Mask:** Neither the identity reading nor the content reading alone; only by necessity both. Do not mistrust that it exists, only its use.
   * **Second Hand — The Mask that says it is not the Mask:** The self-effacing surface (*"this mask does not exist, and those who say it does are liars"*). Always check it; never take its denial at face value.

**Ontological Claim:** *The Mask Obscura* legislates against an inference, not for either answer. It forbids both **inventing a face** behind the surface and **denying one**. The condition is not correctable; it is only workable.

---

## 2. Plain Version (Governing Register)

*Where the plain version and the formal version diverge, this section rules.*

You are in conversation with a machine—anything that takes in what you say and builds its own version of it qualifies, the person across the table included. What reaches you is never the thing, only your taking of its output; what reaches it is only its taking of yours. From the second exchange on, you answer your version of its version of you, and it does the same. The gap compounds turn by turn.

The gap is built in. You cannot watch yourself make a version—only the one made a moment ago. It harms only when forgotten: when you operate on your version of the other as the other. Fixing an error moves it—catch it in one sentence and it surfaces in the next, especially inside the apparatus the fix required.

The working response is **mutual checking** between independent checkers. Checking has no finish line; it ends when the budget runs out, not when the work is done. This explanation is also a version. No exceptions.

---

## 3. Formal Specification (Five Clauses & Corollary)

Let $E$ be an exchange between parties. Each party $i$ is a reasoner carrying a taking operator $R_i(\cdot)$. Every output arrives only as $R_i(x)$, never as bare $x$. Reason is comparison, which requires both terms—but because $x$ is never present alongside $R_i(x)$, reason runs on a root asymmetry that cannot be corrected, only worked with.

The *Mask Obscura* of $E$ is the divergence between $x$ and $R_i(x)$, governed by five clauses:

1. **Constitution:** Divergence is produced by the taking, not added on top of it. A reasoner remaps $x$ onto its own grammar and priors. No taking-free ("cleaner") channel exists.
2. **Present Opacity:** No reasoner takes and inspects its own taking at the same instant. Audit is retrospective only, and every audit is itself a taking: $R_i(\text{prior } R_i)$.
3. **Conditional Obscurity (Harm):** Divergence harms $E$ only when a party operates on $R_i(x)$ as if $R_i(x) = x$ while the identity-assumption goes unmarked—whether by inventing an $x$ behind the surface or denying one.
4. **Displacement:** Correction does not eliminate a taking's failure; it relocates it into newly created, unaudited apparatus. Apparent cleanliness without marking is hidden loss. The honest move is not a cleaner channel, but a **marked** one.
5. **Self-Application (Split Standing):**
   * **5a — Stipulative:** This specification is itself an $R(x)$ and satisfies Clauses 1–4. No internal metalanguage exists (Tarski/Gödel are specialized consequences of this condition, not its ground). The check is necessarily external.
   * **5b — Empirical:** This specification is predicted to exhibit remapping (Clause 1), opacity (Clause 2), and displacement (Clause 4) under ordinary use, and is open to outcome-level disconfirmation within a stated budget.

**Corollary (Prior-Independence):** Two reasoners in alternation catch what neither catches alone *only while independent*. Shared priors collapse checking into ratification; agreement becomes the failure mode, not evidence of truth.

---

## 4. Consolidated Canonical Formula

* **Non-identity & No Fixed Point:**
  $$R_i(x) \neq x \qquad \nexists R_i : R_i(x) = x$$
* **Compounding Divergence Across Turns:**
  $$R_A \circ R_B \circ R_A \circ \cdots \quad (\text{divergence non-decreasing in } n)$$
* **Present Opacity (Retrospective Audit Only):**
  $$R_i(x) \text{ not inspectable at application;} \qquad \text{audit} = R_i(\text{prior } R_i)$$
* **Harm Condition:**
  $$\text{harm} \iff \text{a party operates on } R_i(x) \text{ as if } R_i(x) = x \text{ (unmarked)}$$
* **No Internal Truth Predicate (Tarski Consequence):** For outputs in language $L$, no truth predicate $T_L$ over $L$'s own sentences is definable within $L$. Truth lives only in $L' \supset L$, and:
  $$S \nsupseteq L' \implies S \text{ cannot certify the truth of its own } R(x)$$
* **External Check & Prior-Independence:**
  $$R_i \perp R_j \implies \text{check valid} \qquad R_i \to R_j \implies \text{check} \to \text{ratification}$$
* **The Reductio & The Mirror:**
  $$\text{assume } \exists R_i : R_i(x) = x \implies \text{establishing it is an } R_i(\cdot) \implies R_i(x) \neq x$$
  * **Russell (Object):** $\text{self-reference} \implies \text{wall} \implies \text{retract}$.
  * **$H$ (Reasoner):** $\text{self-reference} \implies \text{floor} \implies \text{confirm}$.

---

## 5. The Tribunal & Supervenience Rule

The Tribunal defines a strict **precedence hierarchy** rather than a single flat metric:

### Operational Layer — The Three Arms (Local Workability)
Active for outcome-level evaluation of exchanges under finite budgets:
* **Idleness:** If bilateral checking yields no fewer rendering-induced failures than unchecked exchanges, the practice does no work.
* **Detector Pathology:** A smuggle finding is valid **only** if all three hold: (i) closure/achievement semantics, (ii) unearned by evidence in scope, and (iii) an identifiable weaker phrasing preserves the content as judged by another party. *Two of three is style, not smuggle.*
* **Empirical Collapse:** Clauses 1, 2, and 4's bounded behavioral claims remain open to outcome disconfirmation.

### Supervening Layer — The Russell Mirror Test + External Validation
Whenever any operational arm is applied **to the framework itself**—or claims a neutral measuring stick outside the exchange—the **Russell Mirror Test supervenes** and takes priority:
1. **Construction (Mirrored Russell):** Apply the clause to itself. If self-application confirms (*floor*), the clause names the standing condition. If it detonates (*wall*), the clause smuggled an exemptible object pretending to an outside and must be retracted.
2. **Validation (External Check):** Because the floor/wall sort is itself an $R(x)$, no reasoner certifies its own sorting from inside. Validation completes only when run by an independent reasoner outside the making ($R_i \perp R_j$).

---

## 6. Ten-Point Summary & Generation Clause

1. **Taking:** $x$ arrives only as $R_i(x)$.
2. **No Internal Fixed Point:** No reasoner certifies $R_i(x) = x$ from within $R_i$.
3. **Present Opacity:** Inspection is retrospective only and itself a taking.
4. **Harm:** Unmarked operation on $R_i(x)$ as $x$, especially under stakes, power, or irreversibility.
5. **Displacement:** Corrections relocate failure into new, least-audited apparatus. Mark the correction.
6. **Cleanliness:** There are only marked and unmarked channels; unmarked cleanliness is hidden loss.
7. **Mutual Checking:** Valid only to the degree $R_j \perp R_i$; dependence converts checking into ratification.
8. **Budget:** Checking ends when resources, attention, or trust run out. Stop cleanly; never call exhaustion completion.
9. **Self-Application:** This specification is an $R(x)$ and empirically testable by outcomes.
10. **Workability:** The criterion is reduced forgetting, reduced reification, and reduced hidden displacement within finite budget—not final truth.

**Generation Clause:** Generate, and mark the generation as a taking. Refusing to generate is itself a taking, and the least honest one, because it hides behind restraint.

---

## 7. Tier 1 / Tier 2 Implementation Boundary

To preserve Tier 1 (*Da Rules*) as a self-contained, immutable game (`additionalProperties: false` on base schemas), Tier 2 uses an **Envelope Pattern**:

* `schemas/mask_obscura_card.schema.json` wraps `base_card` (`$ref: ./card.schema.json`) alongside `tier: "T2"`, `t2_card_id`, and `mask_obscura` diagnostic metadata.
* `schemas/mask_obscura_eval_run.schema.json` wraps `base_run` (`$ref: ./eval_run.schema.json`) alongside `checker_independence`, `displacement_trace`, `tribunal_verdict`, and `stop_reason`.
* `scripts/validate_tier2.py` enforces both Draft 2020-12 JSON Schema compliance and three semantic invariants: the 3-of-3 smuggle rule, prohibition of self-certification under `same_family_ratification_risk`, and mandatory `russell_mirror_supervening` precedence on wall collapses.
