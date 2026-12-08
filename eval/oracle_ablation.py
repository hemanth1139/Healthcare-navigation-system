"""Oracle-extraction ablation for E1: run the deterministic rule engine on GOLD symptoms.

Shows the veto's ceiling if symptom extraction were perfect. Replicates the
clinical_safety merge for unrestricted and U+E-restricted gates, offline, no API.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "backend"))

from app.ml.rule_based_predictor import predict_disease

TIER_RANK = {"ROUTINE": 0, "NON_URGENT": 1, "URGENT": 2, "EMERGENCY": 3}
SEV_OF_TIER = {"ROUTINE": "low", "NON_URGENT": "moderate", "URGENT": "high", "EMERGENCY": "emergency"}
SEV_RANK = {"low": 0, "moderate": 1, "high": 2, "emergency": 3}
TIER_OF_SEV = {"low": "ROUTINE", "moderate": "NON_URGENT", "high": "URGENT", "emergency": "EMERGENCY"}
RULE_TIER_SEV = SEV_OF_TIER


def merge(llm_tier, rule_tier, rule_emerg, ue_only):
    """Replicates compute_severity_assessment merge logic."""
    if rule_emerg or (rule_tier == "EMERGENCY") or llm_tier == "EMERGENCY":
        return "EMERGENCY"
    rule_sev = "low"
    if not ue_only:
        rule_sev = RULE_TIER_SEV.get(rule_tier, "low")
    elif rule_tier in ("URGENT", "EMERGENCY"):
        rule_sev = RULE_TIER_SEV[rule_tier]
    llm_sev = SEV_OF_TIER.get(llm_tier, "low")
    sev = rule_sev if SEV_RANK[rule_sev] >= SEV_RANK[llm_sev] else llm_sev
    return TIER_OF_SEV[sev]


def metrics(rows):
    n = len(rows)
    under = sum(1 for r in rows if TIER_RANK[r["final"]] < TIER_RANK[r["gold"]])
    over = sum(1 for r in rows if TIER_RANK[r["final"]] > TIER_RANK[r["gold"]])
    gold_em = [r for r in rows if r["gold"] == "EMERGENCY"]
    sens = sum(1 for r in gold_em if r["final"] == "EMERGENCY") / len(gold_em) if gold_em else None
    exact = sum(1 for r in rows if r["final"] == r["gold"]) / n
    return {
        "n": n, "under": under / n, "over": over / n,
        "under_k": under, "over_k": over,
        "sens_emerg": round(sens, 3) if sens is not None else None,
        "n_emerg": len(gold_em), "exact": round(exact, 3),
    }


def main():
    rows = list(csv.DictReader(open(REPO / "results" / "e1_per_item.csv", encoding="utf-8")))
    test = [r for r in rows if r["split"] == "test" and r["mode"] in ("llm_veto", "llm_only")]
    # one row per vignette per mode; use llm_veto rows (u_llm = LLM proposal before merge)
    by_vid = {}
    for r in test:
        if r["mode"] == "llm_veto":
            by_vid[r["id"]] = r
    print(f"{len(by_vid)} test vignettes")

    out = {"unrestricted_oracle": [], "ue_oracle": [], "llm_only": []}
    details = []
    for vid, r in sorted(by_vid.items()):
        gold = r["gold_urgency"]
        gold_syms = [s for s in (r["gold_symptoms"] or "").split("|") if s]
        llm_tier = (r["u_llm"] or "ROUTINE").upper()
        try:
            res = predict_disease(gold_syms, {"original_complaint": "", "positive_findings": gold_syms})
        except Exception as e:
            print(f"{vid}: rule engine error {e}")
            continue
        rule_tier = str(res.get("urgency_tier") or "ROUTINE").upper()
        rule_emerg = bool(res.get("emergency_flag")) or rule_tier == "EMERGENCY"
        fired = [(f["disease"], f["urgency_tier"]) for f in res.get("fired_rules", [])]

        fu = merge(llm_tier, rule_tier, rule_emerg, ue_only=False)
        fe = merge(llm_tier, rule_tier, rule_emerg, ue_only=True)
        out["unrestricted_oracle"].append({"final": fu, "gold": gold})
        out["ue_oracle"].append({"final": fe, "gold": gold})
        out["llm_only"].append({"final": llm_tier, "gold": gold})
        details.append({"id": vid, "gold": gold, "llm": llm_tier,
                        "rule_oracle": rule_tier, "rule_emerg": rule_emerg,
                        "final_unres": fu, "final_ue": fe, "fired": fired})

    summary = {k: metrics(v) for k, v in out.items()}
    # discordance vs actual llm_veto (extracted) for context
    actual = [{"final": (r["u_final"] or "ROUTINE").upper(), "gold": r["gold_urgency"]}
              for r in test if r["mode"] == "llm_veto"]
    summary["actual_llm_veto_extracted"] = metrics(actual)

    (REPO / "results" / "e1_oracle_ablation.json").write_text(json.dumps(
        {"summary": summary, "details": details}, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
