"""
Independent Scheme Eligibility Oracle derived directly from `backend/healthcare_schemes.json`.

IMPORTANT METHODOLOGICAL NOTE:
This oracle does NOT import or call `app.rag.scheme_rules` or `app.rag.pipeline`.
However, because both this oracle and the production engine read the same underlying
scheme specification (`backend/healthcare_schemes.json`), agreement between them
measures **implementation fidelity** to that specification rather than external legal truth.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SCHEMES_JSON_PATH = Path(__file__).resolve().parent.parent / "backend" / "healthcare_schemes.json"


def load_schemes_raw() -> List[Dict[str, Any]]:
    return json.loads(SCHEMES_JSON_PATH.read_text(encoding="utf-8"))


def _parse_age_bounds_oracle(age_group_str: str) -> Tuple[Optional[int], Optional[int]]:
    txt = (age_group_str or "").lower()
    if not txt or "all ages" in txt:
        return None, None
    if "newborn" in txt:
        return 0, 1
    if "pregnant" in txt or "lactating" in txt:
        return None, None
    m = re.search(r"(\d+)\s*(?:years?|yrs?)?\s*(?:and\s+)?(?:above|or above|\+|plus)", txt)
    if m:
        return int(m.group(1)), None
    m = re.search(r"(\d+)\s*(?:to|-|–)\s*(\d+)", txt)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r"(?:below|under|up to|upto)\s+(\d+)", txt)
    if m:
        return None, int(m.group(1))
    return None, None


def _parse_income_limit_oracle(income_str: str, bpl_str: str, beneficiaries_str: str) -> Tuple[Optional[float], bool]:
    txt = (income_str or "").lower().strip()
    bpl_l = (bpl_str or "").lower()
    is_bpl_secc = "secc 2011" in (txt + " " + bpl_l) or "bpl required" in bpl_l

    if not txt or any(
        x in txt
        for x in (
            "n/a",
            "no income",
            "no ceiling",
            "no fixed",
            "no single universal",
            "no universal income ceiling",
            "applicable bpl threshold",
            "varies by",
            "not income-restricted",
        )
    ):
        # No numeric INR ceiling stated in JSON (even if SECC 2011 / BPL required)
        return None, is_bpl_secc

    if "per month" in txt:
        # e.g. ESIC: ₹21,000 per month (₹25,000 for persons with disabilities) -> annualize
        nums = [int(n) for n in re.findall(r"(\d{4,})", txt.replace(",", "").replace("₹", ""))]
        if nums:
            return float(nums[0] * 12), is_bpl_secc
        return None, is_bpl_secc

    lakh = re.search(r"(\d+(?:\.\d+)?)\s*lakh", txt)
    if lakh:
        return float(lakh.group(1)) * 100000.0, is_bpl_secc

    nums = [int(n) for n in re.findall(r"(\d{4,})", txt.replace(",", "").replace("₹", ""))]
    if nums:
        return float(max(nums)), is_bpl_secc

    return None, is_bpl_secc


def evaluate_profile_oracle(scheme: Dict[str, Any], profile: Dict[str, Any]) -> Dict[str, Any]:
    """
    Independently evaluate a patient profile against a scheme record from `healthcare_schemes.json`.
    Returns:
      status: ELIGIBLE | NOT_ELIGIBLE | POSSIBLY_ELIGIBLE | INSUFFICIENT_INFORMATION
      criteria: dict[field_key -> PASS | FAIL | UNKNOWN]
    """
    sid = str(scheme.get("scheme_id") or "")
    sname = str(scheme.get("scheme_name") or "")
    state_str = str(scheme.get("state") or "")
    ec = scheme.get("eligibility_criteria") or {}
    age_group = str(ec.get("age_group") or "")
    income_raw = str(ec.get("income_limit_per_annum_inr") or "")
    bpl_raw = str(ec.get("bpl_or_secc_required") or "")
    beneficiaries = str(ec.get("target_beneficiaries") or "")
    blob = f"{sname} {age_group} {beneficiaries} {income_raw}".lower()

    criteria: Dict[str, str] = {}

    # 1. State residency (Tamil Nadu state schemes)
    is_tn = sid.startswith("scheme_TN") or state_str.strip().lower() == "tamil nadu"
    if is_tn:
        st = profile.get("state")
        if st is None or str(st).strip() == "":
            criteria["state"] = "UNKNOWN"
        else:
            criteria["state"] = "PASS" if "tamil nadu" in str(st).lower() else "FAIL"

    # 2. Age bounds (plus newborn rule)
    age_min, age_max = _parse_age_bounds_oracle(age_group)
    is_newborn = any(w in blob for w in ("newborn", "infant", "baby care", "neonatal"))
    age_val = profile.get("age")
    if is_newborn:
        if age_val is None or str(age_val).strip() == "":
            criteria["age"] = "UNKNOWN"
        else:
            criteria["age"] = "PASS" if int(age_val) <= 1 else "FAIL"
    elif age_min is not None or age_max is not None:
        if age_val is None or str(age_val).strip() == "":
            criteria["age"] = "UNKNOWN"
        else:
            a = int(age_val)
            ok = (age_min is None or a >= age_min) and (age_max is None or a <= age_max)
            criteria["age"] = "PASS" if ok else "FAIL"

    # 3. Income / BPL / SECC
    income_ceiling, is_bpl_secc = _parse_income_limit_oracle(income_raw, bpl_raw, beneficiaries)
    # Note: for ESIC, disability raises monthly cap from 21k to 25k in JSON text
    if sid == "scheme_C04" and profile.get("disability_status") == "Yes":
        income_ceiling = 25000.0 * 12.0
    if income_ceiling is not None:
        inc = profile.get("annual_income")
        if inc is None or str(inc).strip() == "":
            criteria["annual_income"] = "UNKNOWN"
        else:
            # "Less than ₹120000" for CMCHIS vs <= ceiling
            if "less than" in income_raw.lower():
                criteria["annual_income"] = "PASS" if float(inc) < income_ceiling else "FAIL"
            else:
                criteria["annual_income"] = "PASS" if float(inc) <= income_ceiling else "FAIL"
    elif is_bpl_secc:
        # SECC 2011 / BPL targeted with no stated numeric INR ceiling -> never numeric FAIL
        criteria["annual_income"] = "UNKNOWN"

    # 4. Employment restriction
    is_central_emp = "central government employee" in blob or "cghs" in blob
    is_esic = "esic" in blob
    is_pensioner = "pensioner" in blob and "employee" not in sname.lower()
    is_tn_emp = ("government employee" in blob or "government employees" in blob) and is_tn and not is_pensioner and not is_central_emp
    if is_central_emp or is_esic or is_pensioner or is_tn_emp:
        emp = profile.get("employment_status")
        if emp is None or str(emp).strip() == "":
            criteria["employment_status"] = "UNKNOWN"
        else:
            if is_central_emp:
                ok = emp in ("Government Employee", "Retired/Pensioner")
            elif is_tn_emp:
                ok = emp == "Government Employee"
            elif is_pensioner:
                ok = emp == "Retired/Pensioner"
            else:  # ESIC
                ok = emp in ("Private Sector Employee", "Government Employee")
            criteria["employment_status"] = "PASS" if ok else "FAIL"

    # 5. Disability targeting
    is_disability = (
        sid == "scheme_C05"
        or "udid" in beneficiaries.lower()
        or "national trust" in blob
        or ("disabilit" in beneficiaries.lower() and not is_esic)
    )
    if is_disability:
        dis = profile.get("disability_status")
        if dis is None or str(dis).strip() == "":
            criteria["disability_status"] = "UNKNOWN"
        else:
            criteria["disability_status"] = "PASS" if dis == "Yes" else "FAIL"

    # 6. Maternity targeting
    is_maternity = any(w in blob for w in ("pregnant", "pregnancy", "lactating", "maternity", "antenatal", "postnatal"))
    if is_maternity:
        gender = (profile.get("gender") or "").strip().lower()
        preg = profile.get("pregnancy_status")
        if gender and gender not in ("female", "f", "woman"):
            criteria["pregnancy_status"] = "FAIL"
        elif preg is None or str(preg).strip() == "":
            criteria["pregnancy_status"] = "UNKNOWN"
        else:
            criteria["pregnancy_status"] = "PASS" if preg == "Yes" else "FAIL"

    # Aggregate final oracle status
    vals = list(criteria.values())
    if any(v == "FAIL" for v in vals):
        status = "NOT_ELIGIBLE"
    elif any(v == "UNKNOWN" for v in vals):
        status = "INSUFFICIENT_INFORMATION"
    elif vals and all(v == "PASS" for v in vals):
        status = "ELIGIBLE"
    else:
        status = "POSSIBLY_ELIGIBLE"

    return {"status": status, "criteria": criteria}
