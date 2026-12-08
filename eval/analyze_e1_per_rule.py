"""Per-rule firing analysis for E1 (offline; uses stored extractions, no LLM)."""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "backend"))

from app.ml.rule_based_predictor import predict_disease

TIER = {"ROUTINE": 0, "NON_URGENT": 1, "URGENT": 2, "EMERGENCY": 3}

stats = defaultdict(lambda: {"fired": 0, "harmful": 0, "safe": 0, "helpful": 0})
per_vignette = []
n = 0
with open(REPO / "results" / "e1_per_item.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["mode"] != "llm_veto" or r["split"] != "test":
            continue
        n += 1
        syms = [s for s in r["extracted_symptoms"].split("|") if s and s != "nan"]
        gold = r["gold_urgency"]
        res = predict_disease(syms, None)
        fired = res.get("fired_rules") or []
        per_vignette.append({"id": r["id"], "gold": gold, "fired": [x["disease"] for x in fired]})
        for fr in fired:
            st = stats[fr["disease"]]
            st["fired"] += 1
            if TIER[fr["urgency_tier"]] > TIER[gold]:
                st["harmful"] += 1
            else:
                st["safe"] += 1
            if TIER[fr["urgency_tier"]] == TIER[gold]:
                st["helpful"] += 1

out = {
    "n_vignettes": n,
    "note": "harmful = fired rule tier > gold tier; safe = tier <= gold; helpful = tier == gold. cumulative_data=None so text-pattern fallbacks may undercount.",
    "rules": {k: v for k, v in sorted(stats.items(), key=lambda x: -x[1]["fired"])},
}
(REPO / "results" / "e1_per_rule_metrics.json").write_text(json.dumps(out, indent=2))
with open(REPO / "results" / "e1_per_rule_firings.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "gold", "fired"])
    w.writeheader()
    for row in per_vignette:
        row["fired"] = "|".join(row["fired"])
        w.writerow(row)
for k, v in out["rules"].items():
    print(f"{v['fired']:3d} fired | harmful {v['harmful']:2d} | {k}")
print("distinct rules fired:", len(stats))
