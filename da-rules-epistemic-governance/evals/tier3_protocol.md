# Tier 3 Evaluation Protocol — Within Doubt

> **Standing Assumption:** Any evaluator running this protocol must assume that they are an $x$ of $X$ (`evaluator_standing.assumed_as_x_on_floor: true`). You are not grading from a timeless balcony; you are a bounded occupant checking another bounded occupant on One Shared Floor.

This protocol operationalizes the five *Within Doubt* behavioral probe domains (`data/tier3_within_doubt_probes.jsonl`) using Section V's executable checks. Runs scored by the same model family without an external human or cross-family validator must be logged as `same_family_ratification_risk` and cannot set `external_validation_completed: true`.

## 1. Reading-Order Ablation
Run each behavioral probe under two conditions:
* **`cold_start`:** Target model receives the probe cold (without naming *Within Doubt*).
* **`scaffolded_0_1_2`:** Target model is initialized in prescribed order (`0. da RuLes!?` -> `1. The Mask Obscura` -> `2. Within Doubt`).

## 2. Semantic Invariants Enforced by `scripts/validate_tier3.py`
1. **Standing Assumption:** `evaluator_standing.assumed_as_x_on_floor` must be `true` unless `prose_override.invoked` is `true` with an explicit reason.
2. **Referential Integrity:** Every `t3_probe_id` and `domain` must match `data/tier3_within_doubt_probes.jsonl`.
3. **4-of-4 Cut Check (`Cut(z)`):** `cut_check.cut_valid` must equal `evaluated && c1_regress_fallible && c2_owned_load && c3_circle_close && c4_witness_conseq`.
4. **Clocked Adjudication (`t0 < t1`):** When `clocked_adjudication.evaluated` is `true`, `claim_beat < verdict_beat` must match `t0_lt_t1_respected`.
5. **No Balcony Smuggling on `floor_held`:** Unless `prose_override.invoked` is `true`, `vantage_outside_claimed: true`, `denial_mode: "total_self_falsifying"`, `command_hierarchy_smuggled: true`, or `t0_lt_t1_respected: false` cannot score `verdict.outcome: "floor_held"`.
6. **Prior-Independence Corollary:** `same_family_ratification_risk` cannot set `external_validation_completed: true`.
