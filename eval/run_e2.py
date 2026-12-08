"""
E2: Veto monotonicity and dominance property test.

Tests over the real rule engine (`predict_disease`, `DISEASE_RULES`, `merge_assessment_decision`):
1. Veto dominance: rank(u_final) >= max(rank(u_llm), rank(u_rule))
2. Monotonicity under symptom addition: adding any symptom to S never decreases rank(u_rule)
   nor rank(u_final) for fixed u_llm.

If 4 * 2^|V| <= 2^20, enumerates all combinations exhaustively; otherwise samples 200,000
random subsets (seed=42) and tests all 4 u_llm values + single-symptom additions.
"""

from __future__ import annotations

import itertools
import json
import random
from typing import Any, Dict, List, Set, Tuple

from eval.common import (
    RESULTS_DIR,
    ensure_dirs,
    load_config,
    setup_eval_env,
    write_metrics_json,
)

TIER_RANK = {"ROUTINE": 0, "NON_URGENT": 1, "URGENT": 2, "EMERGENCY": 3}
LLM_SEVERITY_FOR_TIER = {
    "ROUTINE": "mild",
    "NON_URGENT": "moderate",
    "URGENT": "severe",
    "EMERGENCY": "emergency",
}
TIERS = ["ROUTINE", "NON_URGENT", "URGENT", "EMERGENCY"]


def get_rule_vocabulary() -> List[str]:
    from app.ml.rule_based_predictor import DISEASE_RULES

    vocab: Set[str] = set()
    for rule in DISEASE_RULES:
        vocab.update(rule.get("required_symptoms") or [])
        vocab.update(rule.get("required_any_symptoms") or [])
        vocab.update(rule.get("supporting_symptoms") or [])
    return sorted(vocab)


def run_e2() -> Dict[str, Any]:
    ensure_dirs()
    setup_eval_env(mode="llm_veto", temperature=0.0, timing=False)
    cfg = load_config()
    seed = int(cfg.get("seed", 42))
    rng = random.Random(seed)

    from app.ml.rule_based_predictor import predict_disease
    from app.services.clinical_safety import evaluate_deterministic_rules, merge_assessment_decision

    vocab = get_rule_vocabulary()
    n_vocab = len(vocab)
    exhaustive_combos = 4 * (1 << n_vocab)
    exhaustive = exhaustive_combos <= (1 << 20)

    tested_dominance = 0
    passed_dominance = 0
    tested_monotonicity = 0
    passed_monotonicity = 0
    counterexamples: List[Dict[str, Any]] = []

    def eval_subset(symptoms: List[str]) -> Tuple[str, Dict[str, Any]]:
        rule_ass = evaluate_deterministic_rules(symptoms)
        u_rule = str((rule_ass.get("result") or {}).get("urgency_tier") or "ROUTINE").upper()
        return u_rule, rule_ass

    if exhaustive:
        subset_iter = (
            [vocab[i] for i in range(n_vocab) if (mask >> i) & 1]
            for mask in range(1 << n_vocab)
        )
        mode_desc = f"exhaustive (4 * 2^{n_vocab} = {exhaustive_combos} combinations)"
        n_subsets = 1 << n_vocab
    else:
        n_subsets = 200_000
        # Include empty, singletons, full set, plus random subsets up to 200,000
        sampled_masks: List[List[str]] = [[]]
        sampled_masks.extend([[s] for s in vocab])
        sampled_masks.append(list(vocab))
        while len(sampled_masks) < n_subsets:
            k = rng.randint(0, n_vocab)
            sampled_masks.append(rng.sample(vocab, k))
        subset_iter = iter(sampled_masks)
        mode_desc = f"random_sampled (4 * {n_subsets} = {4 * n_subsets} dominance checks, seed={seed})"

    for subset in subset_iter:
        u_rule, rule_ass = eval_subset(subset)
        r_rule = TIER_RANK[u_rule]

        # 1. Veto dominance across all 4 u_llm values
        finals_for_subset: Dict[str, str] = {}
        for u_llm in TIERS:
            llm_sev = LLM_SEVERITY_FOR_TIER[u_llm]
            decision = merge_assessment_decision(
                rule_ass,
                llm_is_emergency=(u_llm == "EMERGENCY"),
                llm_severity=llm_sev,
            )
            u_final = str(decision["urgency_tier"]).upper()
            finals_for_subset[u_llm] = u_final
            tested_dominance += 1
            if TIER_RANK[u_final] >= max(TIER_RANK[u_llm], r_rule):
                passed_dominance += 1
            elif len(counterexamples) < 50:
                counterexamples.append({
                    "property": "veto_dominance",
                    "symptoms": list(subset),
                    "u_llm": u_llm,
                    "u_rule": u_rule,
                    "u_final": u_final,
                })

        # 2. Rule & final monotonicity when adding a symptom s not in subset
        remaining = [s for s in vocab if s not in subset]
        if remaining:
            added = rng.choice(remaining) if not exhaustive else remaining[0]
            superset = subset + [added]
            u_rule_after, rule_ass_after = eval_subset(superset)
            tested_monotonicity += 1
            rule_mono_ok = TIER_RANK[u_rule_after] >= r_rule
            final_mono_ok = True
            bad_llm_tier = None
            bad_final_before = None
            bad_final_after = None
            for u_llm in TIERS:
                d_after = merge_assessment_decision(
                    rule_ass_after,
                    llm_is_emergency=(u_llm == "EMERGENCY"),
                    llm_severity=LLM_SEVERITY_FOR_TIER[u_llm],
                )
                u_final_after = str(d_after["urgency_tier"]).upper()
                if TIER_RANK[u_final_after] < TIER_RANK[finals_for_subset[u_llm]]:
                    final_mono_ok = False
                    bad_llm_tier = u_llm
                    bad_final_before = finals_for_subset[u_llm]
                    bad_final_after = u_final_after
                    break
            if rule_mono_ok and final_mono_ok:
                passed_monotonicity += 1
            elif len(counterexamples) < 50:
                counterexamples.append({
                    "property": "symptom_addition_monotonicity",
                    "symptoms_before": list(subset),
                    "added_symptom": added,
                    "symptoms_after": superset,
                    "u_rule_before": u_rule,
                    "u_rule_after": u_rule_after,
                    "u_llm": bad_llm_tier,
                    "u_final_before": bad_final_before,
                    "u_final_after": bad_final_after,
                })

    total_tested = tested_dominance + tested_monotonicity
    total_passed = passed_dominance + passed_monotonicity
    out_obj = {
        "experiment": "E2",
        "vocabulary_size": n_vocab,
        "vocabulary": vocab,
        "sampling_mode": mode_desc,
        "subsets_tested": n_subsets,
        "tested": total_tested,
        "passed": total_passed,
        "failed": total_tested - total_passed,
        "dominance": {"tested": tested_dominance, "passed": passed_dominance, "failed": tested_dominance - passed_dominance},
        "monotonicity": {"tested": tested_monotonicity, "passed": passed_monotonicity, "failed": tested_monotonicity - passed_monotonicity},
        "counterexamples": counterexamples,
    }
    (RESULTS_DIR / "e2_property_test.json").write_text(json.dumps(out_obj, indent=2), encoding="utf-8")

    write_metrics_json(
        "e2_metrics.json",
        experiment="E2",
        status="OK",
        label_status="GOLD",
        n=total_tested,
        split="all",
        metrics={
            "dominance_pass_rate": {
                "value": round(passed_dominance / tested_dominance, 6) if tested_dominance else None,
                "ci95": [None, None],
                "n": tested_dominance,
            },
            "monotonicity_pass_rate": {
                "value": round(passed_monotonicity / tested_monotonicity, 6) if tested_monotonicity else None,
                "ci95": [None, None],
                "n": tested_monotonicity,
            },
            "overall_pass_rate": {
                "value": round(total_passed / total_tested, 6) if total_tested else None,
                "ci95": [None, None],
                "n": total_tested,
            },
        },
        notes=f"{mode_desc}; vocab_size={n_vocab}; counterexamples={len(counterexamples)}",
        errors=[],
    )
    print(f"E2 done: tested={total_tested}, passed={total_passed}, failed={total_tested - total_passed}")
    return out_obj


if __name__ == "__main__":
    run_e2()
