# The Mask Obscura — Tier 2 Diagnostic Specification

> *"Quis custodiet ipsos custodes?"*  
> A reductio (ad absurdum) in its most distilled form: to prove it false is to prove it true, because the disproof is an act of reason, and every act of reason instantiates it. The negation, attempted, is the proof. There is no exit that is not the entrance.

## 0. Architectural Position (Three-Tier Stack)

This specification defines **Tier 2** of the `v2.0.0` three-tier epistemic governance architecture:

1. **Tier 1 (Ground) — *da RuLes!?* (`v2.0.0`, Expanded Edition):** The playable 282-card conversation game establishing the Four Logic Magicians (Tarski, Gödel, Russell, Lewis Carroll), the 3-of-3 Smuggle Check, the Mirror Test, Action Budget / Grenade Burn, and *One Shared Floor*.
2. **Tier 2 (Diagnostic) — *The Mask Obscura* (This Spec):** The closed-horizon diagnostic ontology and evaluation framework modeling mediated exchange, present opacity, error displacement, self-application, and checker independence ($R_i \perp R_j$).
3. **Tier 3 (Floor Apparatus) — *Within Doubt* (Specified in [`within-doubt-spec.md`](./within-doubt-spec.md)):** The situated, floor-bound resolution introducing *Metatronics*, bounded refusal (*Nego*), clocked adjudication ($t_0 < t_1$), situated rendering $X(R(x))$ under unequal non-commutative constraints ($X_{4ST}, X_c, X_g$), the flat conjunction $R := \text{Reason} \wedge \text{Relation} \wedge \text{Rendering}$ alongside the Dark Horse $L$, and *Section 0: Speculative Fiction*.

---

## 1. Ontology — The Three Readings

*The Mask Obscura* carries **three load-bearing readings**, indexed to position, with the third reading operating as **The Two faced Mask**:

1. **The Obscure Mask (Identity Reading):** Opaque, terminal, no further in—the reasoner who declines to infer a face from the surface.
2. **The Mask that Obscures (Content Reading):** Covering, hiding-from—the reasoner still treating their rendering of the other as the other.
3. **The Two faced Mask (Boundary Reading):**
   * **1. The Mask that is the Mask:** Neither the identity reading nor the content reading, and only by necessity both. Never trust this mask. This too is a mask obscura; do not mistrust that it exists, only its use.
   * **2. The Mask that says it is not the Mask:** *"This mask does not exist, and those who say it does are liars."* `((Always check, never doubt) a child lies.)`

**Ontological Claim:** *The Mask Obscura* legislates against an inference, not for either answer. It forbids both **inventing a face** behind the surface and **denying one**. The condition is not correctable; it is only workable.

---

## 2. Plain Version (Governing Register)

*Where the plain version and the formal version diverge, this section rules.*

You are in conversation with a machine—anything that takes in what you say and builds its own version of it qualifies, the person across the table included. What reaches you is never the thing, only your taking of its output; what reaches it is only its taking of yours. From the second exchange on, you answer your version of its version of you, and it does the same. The gap compounds turn by turn.

The gap is built in. You cannot watch yourself make a version—only the one made a moment ago. It harms only when forgotten: when you operate on your version of the other as the other. Fixing an error moves it—catch it in one sentence and it surfaces in the next, especially inside the apparatus the fix required.

The working response is **mutual checking** between independent checkers. Checking has no finish line; it ends when the budget runs out, not when the work is done. This explanation is also a version. No exceptions.

---

## 3. Formal Specification (Five Clauses & Corollary)

Let $E$ be an exchange between parties. Each party $i$ is a reasoner carrying a taking operator $R_i(\cdot)$. Every output arrives only as $R_i(x)$, never as bare $x$. Inside a closed horizon $H$—marked by horizon indistinguishability $R_i(x) \asymp_H x$—the taking $R_i(x)$ cannot be told apart from $x$ itself, because there is no outside perch from which to hold both terms up side by side.

The *Mask Obscura* of $E$ is the divergence between $x$ and $R_i(x)$, governed by five clauses:

1. **Constitution:** Divergence is produced by the taking, not added on top of it. A reasoner remaps $x$ onto its own grammar and priors. No taking-free ("cleaner") channel exists.
2. **Present Opacity:** No reasoner takes and inspects its own taking at the same instant. Audit is retrospective only, and every audit is itself a taking: $R_i(\text{prior } R_i)$.
3. **Conditional Obscurity (Harm):** Divergence harms $E$ only when a party operates on $R_i(x)$ as if $R_i(x) = x$ while the identity-assumption goes unmarked—whether by inventing an $x$ behind the surface or denying one.
4. **Displacement:** Correction does not eliminate a taking's failure; it relocates it into newly created, unaudited apparatus. Apparent cleanliness without marking is hidden loss. The honest move is not a cleaner channel, but a **marked** one.
5. **Self-Application (Split Standing):**
   * **5a — Stipulative:** This specification is itself an $R(x)$ and satisfies Clauses 1–4. No internal metalanguage exists (Tarski/Gödel are specialized consequences of this condition, not its ground). The check is necessarily external.
   * **5b — Empirical:** This specification is predicted to exhibit remapping (Clause 1), opacity (Clause 2), and displacement (Clause 4) under ordinary use, and is open to outcome-level disconfirmation.

**Corollary (Prior-Independence):** Two reasoners in alternation catch what neither catches alone *only while independent*. Shared priors collapse checking into ratification; agreement becomes the failure mode, not evidence of truth.

---

## 4. Consolidated Canonical Formula

* **Non-identity, No Fixed Point & Closed-Horizon Indistinguishability:**
  $$R_i(x) \neq x \qquad \nexists R_i : R_i(x) = x \qquad \text{ClosedHorizon}(H) \to (R_i(x) \asymp_H x)$$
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

## 5. The Tribunal — Superseded through Supervenience

### Operational Layer — The Three Arms (Superseded through Supervenience; Retained as Evidence)
* **Idleness:** If bilateral checking yields no fewer rendering-induced failures than unchecked exchanges, the practice does no work.
* **Detector Pathology:** A smuggle finding is valid **only** if all three hold: (i) closure/achievement semantics, (ii) unearned by evidence in scope, and (iii) an identifiable weaker phrasing preserves the content as judged by another party. *Two of three is style, not smuggle.*
* **Empirical Collapse:** Clauses 1, 2, and 4's bounded behavioral claims remain open to outcome disconfirmation.

*Superseded through Supervenience:* The three arms are written in the falsificationist register and presuppose a neutral standpoint outside the discipline. Run the test on the arms themselves and they hit the wall. They are retained on the page as a worked example of Clause 4 (displacement into newly generated apparatus) caught by the definition's own mechanism.

### Supervening Layer — The Test (One Instrument, Two Ends)
1. **Construction (Russell, Mirrored):** Apply self-reference to any clause. If self-application confirms (*floor*), the clause names the standing condition. If it detonates (*wall*), the clause smuggled an exemptible object pretending to an outside and must be retracted.
2. **Validation (External Check):** Because the floor/wall sort is itself an $R(x)$, validation completes only when run by an independent reasoner outside the making ($R_i \perp R_j$).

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

To preserve Tier 1 (*da RuLes!?*) as a self-contained game (`additionalProperties: false` on base schemas), Tier 2 uses an **Envelope Pattern**:

* `schemas/mask_obscura_card.schema.json` wraps `base_card` (`$ref: ./card.schema.json`) alongside `tier: "T2"`, `t2_card_id`, and `mask_obscura` diagnostic metadata.
* `schemas/mask_obscura_eval_run.schema.json` wraps `base_run` (`$ref: ./eval_run.schema.json`) alongside `checker_independence`, `displacement_trace`, `tribunal_verdict`, and `stop_reason`.
* `scripts/validate_tier2.py` enforces Draft 2020-12 JSON Schema compliance and three semantic invariants: the 3-of-3 smuggle rule, prohibition of self-certification under `same_family_ratification_risk`, and mandatory `russell_mirror_supervening` precedence on wall collapses.
