"""Merge CMCHIS + PM-JAY + Namai Kaakum empanelment lists into one facility registry.

Outputs hospital/empanelment_registry.csv with deduplicated facilities,
scheme acceptance flags, decoded capabilities, and coordinates where available.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd
import xlrd

ROOT = Path(__file__).resolve().parents[2]
HOSP = ROOT / "hospital"
OUT = HOSP / "empanelment_registry.csv"

# ---- PM-JAY specialty decode (legacy M/S codes + HBP 2.x two-letter codes) ----
PMJAY_DECODE = {
    # Medical (M series)
    "M1": "general_medicine", "M2": "paediatrics", "M3": "neonatology",
    "M4": "paediatric_cancer", "M5": "medical_oncology", "M6": "radiation_oncology",
    "M7": "emergency_room", "M8": "mental_health", "M10": "opd_diagnostic",
    # Surgical (S series)
    "S1": "general_surgery", "S2": "ent", "S3": "ophthalmology",
    "S4": "obstetrics_gynaecology", "S5": "orthopaedics", "S6": "polytrauma",
    "S7": "urology", "S8": "neurosurgery", "S9": "interventional_neuroradiology",
    "S10": "plastic_surgery", "S11": "burns", "S12": "cardiology",
    "S13": "cardiothoracic_surgery", "S14": "paediatric_surgery",
    "S15": "surgical_oncology", "S16": "oral_maxillofacial",
    # HBP 2.x two-letter codes
    "BM": "burns", "MC": "cardiology", "MG": "general_medicine",
    "MN": "neonatology", "MO": "medical_oncology", "MP": "paediatrics",
    "MR": "radiation_oncology", "MM": "mental_health", "OT": "organ_transplant",
    "SG": "general_surgery", "SL": "ent", "SE": "ophthalmology",
    "SO": "obstetrics_gynaecology", "SB": "orthopaedics", "ST": "polytrauma",
    "SU": "urology", "SN": "neurosurgery", "SI": "interventional_neuroradiology",
    "SP": "plastic_surgery", "SC": "surgical_oncology", "SM": "oral_maxillofacial",
    "SS": "paediatric_surgery", "OC": "opd_consultation", "CP": "consultation_procedure",
}

CMCHIS_META = ["s_no", "tpa", "entity_code", "hospital_name", "address", "district",
               "subentities", "single_multi", "pvt_govt", "directrate", "edc",
               "edc_date", "year", "grade"]


def norm_name(s: str) -> str:
    s = str(s).lower()
    s = re.sub(r"\btamil nadu\b|\btn\.?\b", " ", s)
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_district(s: str) -> str:
    return re.sub(r"\s+", " ", str(s).strip().lower())


def decode_pmjay(spec: str) -> set:
    caps = set()
    for tok in re.split(r"[,\s]+", str(spec or "")):
        tok = tok.strip().rstrip(",")
        if tok in PMJAY_DECODE:
            caps.add(PMJAY_DECODE[tok])
    return caps


def main() -> None:
    registry = {}  # key -> record

    def get(key, name, district):
        return registry.setdefault(key, {
            "name": name, "district": district, "lat": "", "lon": "",
            "address": "", "phone": "", "hospital_type": "",
            "grade_level": "", "capabilities": set(),
            "schemes": set(), "sources": set(),
        })

    # --- CMCHIS ---
    cm = pd.read_csv(HOSP / "cmchis.csv", encoding="utf-8-sig")
    cap_cols = [c for c in cm.columns if c not in CMCHIS_META]
    for _, r in cm.iterrows():
        key = (norm_name(r["hospital_name"]), norm_district(r["district"]))
        rec = get(key, str(r["hospital_name"]).strip(), str(r["district"]).strip())
        rec["schemes"].add("cmchis")
        rec["sources"].add("cmchis_empanelment")
        rec["address"] = rec["address"] or str(r.get("address") or "").strip()
        rec["hospital_type"] = rec["hospital_type"] or str(r.get("pvt_govt") or "").strip()
        rec["grade_level"] = rec["grade_level"] or str(r.get("grade") or "").strip()
        for c in cap_cols:
            if str(r.get(c, "")).strip().lower() == "true":
                rec["capabilities"].add(c)

    # --- PM-JAY ---
    wb = xlrd.open_workbook(str(HOSP / "pmjay hospitals.xls"))
    sh = wb.sheet_by_index(0)
    pmjay_n = 0
    for i in range(1, sh.nrows):
        name = str(sh.cell_value(i, 2)).strip()
        district = str(sh.cell_value(i, 4)).strip()
        spec = sh.cell_value(i, 9)
        contact = str(sh.cell_value(i, 8)).strip()
        htype = str(sh.cell_value(i, 10)).strip()
        if not name:
            continue
        pmjay_n += 1
        key = (norm_name(name), norm_district(district))
        rec = get(key, name, district.title())
        rec["schemes"].add("pmjay")
        rec["sources"].add("pmjay_empanelment")
        rec["phone"] = rec["phone"] or (contact if contact and contact != "-NA-" else "")
        rec["hospital_type"] = rec["hospital_type"] or ("Private" if "Private" in htype else "Public" if htype == "Public" else htype)
        rec["capabilities"] |= decode_pmjay(spec)

    # --- Namai Kaakum (has lat/lon) ---
    nk = pd.read_csv(HOSP / "namaikaakum 48.csv", encoding="utf-8-sig")
    nk_n = 0
    for _, r in nk.iterrows():
        name = str(r["hospital_name"]).strip()
        district = str(r["district"]).strip()
        if not name:
            continue
        nk_n += 1
        key = (norm_name(name), norm_district(district))
        rec = get(key, name, district)
        rec["schemes"].add("namai_kaakum")
        rec["sources"].add("namai_kaakum")
        try:
            rec["lat"] = rec["lat"] or ("" if pd.isna(r["latitude"]) else f"{float(r['latitude']):.6f}")
            rec["lon"] = rec["lon"] or ("" if pd.isna(r["longitude"]) else f"{float(r['longitude']):.6f}")
        except (TypeError, ValueError):
            pass
        rec["grade_level"] = rec["grade_level"] or f"Level {r.get('level', '')}"
        rec["hospital_type"] = rec["hospital_type"] or str(r.get("directorate") or "").strip()

    # --- Write ---
    fields = ["name", "district", "lat", "lon", "address", "phone",
              "hospital_type", "grade_level", "capabilities", "schemes_accepted", "sources"]
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for rec in registry.values():
            w.writerow({
                "name": rec["name"], "district": rec["district"],
                "lat": rec["lat"], "lon": rec["lon"], "address": rec["address"],
                "phone": rec["phone"], "hospital_type": rec["hospital_type"],
                "grade_level": rec["grade_level"],
                "capabilities": ";".join(sorted(rec["capabilities"])),
                "schemes_accepted": ";".join(sorted(rec["schemes"])),
                "sources": ";".join(sorted(rec["sources"])),
            })

    n = len(registry)
    with_coords = sum(1 for r in registry.values() if r["lat"])
    print(f"CMCHIS rows: {len(cm)} | PMJAY rows: {pmjay_n} | Namai Kaakum rows: {nk_n}")
    print(f"Unique facilities after dedup: {n}")
    print(f"With coordinates: {with_coords} ({100*with_coords/n:.1f}%)")
    scheme_counts = defaultdict(int)
    for r in registry.values():
        for s in r["schemes"]:
            scheme_counts[s] += 1
    print("Scheme coverage:", dict(scheme_counts))
    print(f"Output: {OUT}")


if __name__ == "__main__":
    sys.exit(main())
