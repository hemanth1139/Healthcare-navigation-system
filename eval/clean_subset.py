"""Clean-subset sensitivity analysis for E1 simulator confound.

Restricts to test vignettes where NO logged arm hit the default reply
('No additional symptoms...'), then recomputes under/over-triage per arm.
Also reconstructs Veto(U+E) finals from llm_veto rows (same cached LLM
transcripts) and validates against published UE metrics.
"""
import csv
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "backend"))
from app.ml.rule_based_predictor import predict_disease

TIER_RANK = {"ROUTINE": 0, "NON_URGENT": 1, "URGENT": 2, "EMERGENCY": 3}
SEV_OF_TIER = {"ROUTINE": "low", "NON_URGENT": "moderate", "URGENT": "high", "EMERGENCY": "emergency"}
SEV_RANK = {"low": 0, "moderate": 1, "high": 2, "emergency": 3}
TIER_OF_SEV = {"low": "ROUTINE", "moderate": "NON_URGENT", "high": "URGENT", "emergency": "EMERGENCY"}


def ue_merge(llm_tier, extracted):
    """Reconstruct Veto(U+E): rule gate counts only URGENT/EMERGENCY fired rules."""
    res = predict_disease(extracted, {"original_complaint": "", "positive_findings": extracted})
    fired = res.get("fired_rules", [])
    rule_emerg = bool(res.get("emergency_flag")) or str(res.get("urgency_tier")) == "EMERGENCY"
    # U+E: only URGENT/EMERGENCY rules may raise the gate
    ue_tiers = [f["urgency_tier"] for f in fired if f["urgency_tier"] in ("URGENT", "EMERGENCY")]
    rule_tier = "EMERGENCY" if rule_emerg else ("URGENT" if "URGENT" in ue_tiers else "ROUTINE")
    # merge (mirrors clinical_safety)
    if rule_emerg or llm_tier == "EMERGENCY":
        return "EMERGENCY"
    rule_sev = SEV_OF_TIER.get(rule_tier, "low") if rule_tier != "ROUTINE" else "low"
    llm_sev = SEV_OF_TIER.get(llm_tier, "low")
    sev = rule_sev if SEV_RANK[rule_sev] >= SEV_RANK[llm_sev] else llm_sev
    return TIER_OF_SEV[sev]


def metrics(rows):
    n = len(rows)
    if not n:
        return None
    under = sum(1 for r in rows if TIER_RANK[r[0]] < TIER_RANK[r[1]])
    over = sum(1 for r in rows if TIER_RANK[r[0]] > TIER_RANK[r[1]])
    ge = [r for r in rows if r[1] == "EMERGENCY"]
    return {
        "n": n, "under_k": under, "over_k": over,
        "under": round(under / n, 3), "over": round(over / n, 3),
        "sens_em": round(sum(1 for r in ge if r[0] == "EMERGENCY") / len(ge), 3) if ge else None,
        "exact": round(sum(1 for r in rows if r[0] == r[1]) / n, 3),
    }


def main():
    # per-item finals for logged modes
    per_item = [r for r in csv.DictReader(open(REPO / "results" / "e1_per_item.csv", encoding="utf-8"))
                if r["split"] == "test"]
    finals = {}  # (mode, vid) -> final tier
    u_llm = {}
    extracted = {}
    gold = {}
    for r in per_item:
        finals[(r["mode"], r["id"])] = (r["u_final"] or "").upper()
        u_llm[(r["mode"], r["id"])] = (r["u_llm"] or "").upper()
        extracted[(r["mode"], r["id"])] = [s for s in (r["extracted_symptoms"] or "").split("|") if s]
        gold[r["id"]] = r["gold_urgency"]

    # reconstruct UE finals from llm_veto transcripts' extraction + u_llm
    ue_finals = {}
    for vid in gold:
        syms = extracted.get(("llm_veto", vid), [])
        ue_finals[vid] = ue_merge(u_llm.get(("llm_veto", vid), "ROUTINE"), syms)

    # validate reconstruction vs published UE metrics (under .071 over .086 sens .967 exact .843)
    ue_rows = [(ue_finals[v], ue_finals[v], gold[v]) for v in gold]
    # fix tuple shape: (final, gold)
    ue_rows = [(ue_finals[v], gold[v]) for v in gold]
    val = metrics(ue_rows)
    print("UE reconstruction check:", val, "(expect under .071 over .086 sens .967 exact .843)")

    # default-reply flags from transcripts
    sessions = json.load(open(REPO / "results" / "e1_raw_sessions.json"))
    default_hit = {}  # (mode, vid) -> bool
    for s in sessions:
        if s["split"] != "test":
            continue
        hit = any(t["sender"] == "user" and "additional symptom" in t["content"].lower()
                  for t in s.get("transcript", []))
        default_hit[(s["mode"], s["id"])] = hit

    vids = sorted(gold)
    # clean = no default reply in ANY logged arm (llm_only, llm_veto, llm_down; UE shares veto transcripts)
    clean = [v for v in vids
             if not any(default_hit.get((m, v)) for m in ("llm_only", "llm_veto", "llm_down"))]
    print(f"clean vignettes (no default reply in any of 3 logged arms): {len(clean)}/70")

    arms = {
        "llm_only": lambda v: finals.get(("llm_only", v)),
        "llm_veto": lambda v: finals.get(("llm_veto", v)),
        "llm_down": lambda v: finals.get(("llm_down", v)),
        "Veto(U+E)~recon": lambda v: ue_finals.get(v),
    }
    summary = {"all70": {}, "clean_subset": {"n_vignettes": len(clean)}}
    for name, fn in arms.items():
        allrows = [(fn(v), gold[v]) for v in vids if fn(v)]
        cleanrows = [(fn(v), gold[v]) for v in clean if fn(v)]
        summary["all70"][name] = metrics(allrows)
        summary["clean_subset"][name] = metrics(cleanrows)

    # per-arm default counts on test for reference
    dc = {m: sum(1 for v in vids if default_hit.get((m, v))) for m in ("llm_only", "llm_veto", "llm_down")}
    summary["default_reply_counts_logged_arms"] = dc

    (REPO / "results" / "e1_clean_subset.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
