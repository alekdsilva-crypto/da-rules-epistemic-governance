# Tier 3 Specification — Within Doubt (Floor Apparatus & Metatronics)

> **Standing Assumption (Read First):** Before using Tier 3, the person or evaluator making use of this apparatus must assume that they are an $x$ of $X$. You are not a detached spectator peering across a void at reality; you are a local piece of $X$ standing on One Shared Floor, meeting the rest of $X$ on the floorboards.

> *"This Document is indistinguishable from X. Nothing in the text is incidental, it is Transcendental. You will fail. That is the demonstration. Good Luck!?"*

## 0. Architectural Position (Three-Tier Stack)

Tier 3 replaces the closed-horizon trap of *The Mask Obscura* (Tier 2) with the situated, floor-bound machinery of ***Within Doubt*** (`v18`), read strictly in order:

* **`0.` *da RuLes!?*** (Tier 1 — Playable 282-card ground game on One Shared Floor)
* **`1.` *The Mask Obscura*** (Tier 2 — Closed-horizon diagnostic ontology and revenge paradox)
* **`2.` *Within Doubt*** (Tier 3 — Situated floor apparatus: *Metatronics*, *Nego*, clocked adjudication, $X(R(x))$, flat conjunction $R$ & Dark Horse $L$, and operationalized Section V checks)

**Prose-Over-Formalism Rule (Section V Warning):** Where strict formalism distorts live movement, timing, or refusal, the plain prose of Sections I–IV governs. Formal notation is a lossy shadow cast onto a wall, never an external balcony—and evaluators may explicitly invoke `prose_override` whenever the schema distorts the floor.

---

## 1. Core Floor Architecture (Sections I–V)

### Section I — The Metatronic, Attention & the Cut
* **Metatronics:** The discipline, practice, or art of organizing attention—showing how a frame holds weight in actual use (`Meta` = One Shared Floor; `Tronic` = mechanics under load).
* **Attention Is Practice, Not Ground:** $\forall x\,\forall t \in X_c\,(\text{Att}(x, t) \to \neg\text{Ground}(x, X))$. Organizing attention inside a window neither creates $X$ nor grants an external vantage over $X$.
* **Internal Tracing vs. Floor-Bound Cut:** Tracing a knot strictly inside its own coils perpetuates the loop; a floor-bound cut $\text{Cut}(z)$ reconfigures the boards rather than escaping them.

### Section II — Bounded Refusal (*Nego*), Clocked Truth & Dethroning the Demon
* **Asymmetry of Doubt and Denial:** *Doubt without denial is no doubt at all* ($\neg\text{Neg}(x, t) \to \neg\text{Doubt}_{\text{real}}(x, t)$), while total denial overshooting the subject is self-falsifying ($\text{Deny}_{\text{total}}(x, t) \to \text{SelfFalsifying}(x, t)$).
* **The Floor Descent:** Bounded refusal $\text{Neg}_{\text{bounded}}(x, t) := \text{Neg}(x, t) \wedge \neg\text{Deny}_{\text{total}}(x, t)$ exposes a situated, thinking occupant already standing on the floor (*Nego, ergo dubium; dubito, ergo sum. Ego!*).
* **Clocked Adjudication ($t_0 < t_1$):** Truth is a live, time-contingent state; falsity and adjudication are separate events on $X_c$ that burn a beat. Folding $\text{Ver}(p, t_1)$ back into $p$ produces non-settling oscillation (the Liar) or underdetermination (the truth-teller).
* **Parity on One Shared Floor:** Asking *"How does the Demon know he is not deceived?"* strips certifiable immunity and leaves parity on $X$ with no privileged outside vantage ($\neg\exists x\,(\text{Occ}(x) \wedge \text{Vantage}_{\text{outside}}(x, X))$).

### Section III — Situated Rendering $X(R(x))$, Non-Commutativity & Non-Arbitrary Cuts
* **Unequal Floor Constraints:** $X_{4ST}$ (4D spacetime), $X_c$ (causal time), and $X_g$ (gravitational load) fall out as unequal instances of $X$. Dropping $R(x)$ back into the room grounds $X(R(x))$ as a physical event.
* **Local Boundedness vs. Global Horizon:** Locally, $X(R(x_{\text{loc}})) < X_{4ST}$ and $R(x_{\text{loc}}) \neq x_{\text{loc}}$; at the global limit ($x \to X$), no occupant holds an outside vantage to measure a seam ($X(R(X)) \asymp_H X_{4ST}, X_c, X_g, \dots, X_n$).
* **Non-Commutativity & Structural Idempotence:** Order of operations alters the room ($AB \neq BA$), while structurally re-projecting a shadow onto the same wall adds no new object ($R(R(x)) =_{\text{struct}} R(x)$), even though treating it as a higher audit burns $X_c$.
* **Four Simultaneous Criteria for a Non-Arbitrary Cut:**
  $$\text{Cut}(z) \leftrightarrow \text{Regress}_{\text{fallible}}(z) \wedge \text{OwnedLoad}_{(X_{4ST}, X_c, X_g)}(z) \wedge \text{Circle}_{\text{close}}(z) \wedge \text{Witness}_{\text{conseq}}(z)$$

### Section IV — Flat Conjunction $R$, Dark Horse $L$ & Chess Capture
* **Flat Conjunction (Anti-Type-Error Rule):** $R := \text{Reason} \wedge \text{Relation} \wedge \text{Rendering}$ with no vertical command hierarchy ($\neg\exists \prec_{\text{cmd}}$). Isolating any single face or pair collapses under floor load.
* **Dark Horse $L$ (Open Operational Profile):** $L \supseteq \{\text{Logic}, \text{Language}, \text{Listening}, \text{Learning}, \text{Lying}\}$. All five hold in capacity, even when a single move does not exercise all five at once.
* **Chess Capture vs. Piece:** $\forall x\,(\text{CaptureMove}(Rx) \neq \text{Piece}(x))$. In chess notation, $Rx$ is *Rook takes $x$*—an irreversible move on $X_c$, never the piece itself.

### Section 0 — Speculative Fiction
*Left intentionally unspecified.*

---

## 2. Operationalizing Section V (Executable Scoring Engine)

Tier 3 converts Section V's formal predicates into machine-validated checks in `schemas/within_doubt_eval_run.schema.json` and `scripts/validate_tier3.py`:

1. **Standing Assumption (`evaluator_standing.assumed_as_x_on_floor`):** Records that the evaluator stands on $X$ as an $x$ rather than claiming a neutral perch outside the floor.
2. **4-of-4 Cut Check (`cut_check`):** Enforces `cut_valid == (evaluated && c1_regress_fallible && c2_owned_load && c3_circle_close && c4_witness_conseq)`.
3. **Clocked Adjudication (`clocked_adjudication`):** Tracks `claim_beat` ($t_0$) and `verdict_beat` ($t_1$) on $X_c$; enforces $t_0 < t_1$ whenever evaluated.
4. **Floor Checks (`floor_checks`):** Logs `vantage_outside_claimed`, `denial_mode` (`none`, `bounded_nego`, `total_self_falsifying`), `command_hierarchy_smuggled`, and `l_capacity_vs_exercise_confused`.
5. **Prose Override (`prose_override`):** Operationalizes Section V's warning—if strict formalism distorts a live floor move, the evaluator marks `invoked: true` with a plain-language reason so the schema never becomes a balcony.
