"""
Expand healthcare_schemes.json chunks from 3 short sentences to 8-10 rich,
information-dense chunks per scheme.  These chunks include eligibility rules,
required documents, coverage specifics, exclusions and procedural notes so the
vector search actually returns useful context for the LLM to reason over.
"""
import json, os, copy

SRC = os.path.join(os.path.dirname(__file__), "healthcare_schemes.json")

with open(SRC, "r", encoding="utf-8") as f:
    schemes = json.load(f)

def build_rich_chunks(s):
    """Generate 8-10 detailed text chunks from scheme metadata."""
    sid = s.get("scheme_id", "")
    name = s.get("scheme_name", "")
    dept = s.get("department", "")
    state = s.get("state", "")
    url = s.get("official_url", "")
    portal_url = s.get("portal_url") or url
    guidelines_url = s.get("guidelines_url") or url
    benefits = s.get("benefits_summary", "")
    coverage = s.get("coverage_amount_inr", "")
    cashless = s.get("cashless", False)
    ec = s.get("eligibility_criteria", {})
    income_limit = ec.get("income_limit_per_annum_inr", "")
    bpl = ec.get("bpl_or_secc_required", "")
    age_group = ec.get("age_group", "")
    target = ec.get("target_beneficiaries", "")
    docs = ec.get("required_documents", [])
    covered = s.get("key_covered_conditions", [])
    exclusions = s.get("key_exclusions", [])
    where_to_apply = s.get("where_to_apply", "")
    apply_steps = s.get("how_to_apply_steps", [])
    helpline = s.get("helpline", "")

    chunks = []

    # 1. Overview chunk
    chunks.append(
        f"{name} ({sid}) is administered by {dept}. "
        f"It is available in {state}. Official website: {url}. Application portal: {portal_url}. "
        f"Summary: {benefits}"
    )

    # 2. Coverage amount chunk
    cashless_text = "Cashless treatment is available at empanelled hospitals." if cashless else "Reimbursement or direct benefit transfer (DBT) / in-kind support."
    chunks.append(
        f"Coverage under {name}: {coverage}. {cashless_text}"
    )

    # 3. Eligibility criteria chunk
    chunks.append(
        f"Eligibility criteria for {name}: "
        f"Income limit: {income_limit}. "
        f"BPL/SECC required: {bpl}. "
        f"Age group: {age_group}. "
        f"Target beneficiaries: {target}."
    )

    # 4. Required documents chunk
    if docs:
        docs_text = "; ".join(docs)
        chunks.append(
            f"Required documents for {name}: {docs_text}. "
            f"All documents must be valid and original or attested copies as per official guidelines."
        )

    # 5. Covered conditions chunk
    if covered:
        cov_text = "; ".join(covered)
        hospital_note = (
            "Treatment must be at an empanelled or government hospital for cashless benefit."
            if cashless
            else "Benefits are delivered as per scheme guidelines."
        )
        chunks.append(
            f"Conditions and services covered under {name}: {cov_text}. {hospital_note}"
        )

    # 6. Exclusions chunk
    if exclusions:
        exc_text = "; ".join(exclusions)
        chunks.append(
            f"Exclusions and procedures NOT covered under {name}: {exc_text}. "
            f"Patients should verify specific exclusions with the scheme authority before treatment."
        )

    # 7. How to apply chunk (scheme-specific)
    steps_text = " ".join(f"Step {i+1}: {st}" for i, st in enumerate(apply_steps)) if apply_steps else ""
    where_text = f"Where to apply: {where_to_apply}. " if where_to_apply else ""
    helpline_text = f" Helpline: {helpline}." if helpline else ""
    chunks.append(
        f"How to apply for {name}: {where_text}"
        f"Official website: {url}; Application portal: {portal_url}; Guidelines: {guidelines_url}. "
        f"{steps_text}{helpline_text}".strip()
    )

    # 8. State-specific notes (check scheme_id prefix so Central schemes mentioning Tamil Nadu are not misclassified)
    if str(sid).startswith("scheme_TN"):
        chunks.append(
            f"{name} is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu "
            f"under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme."
        )
    else:
        chunks.append(
            f"{name} is a Central Government scheme available across India (including Tamil Nadu) as per notified scheme rules. "
            f"Check with local health authorities or the official portal ({portal_url}) for enrollment details."
        )

    # 9. Key facts chunk
    chunks.append(
        f"Key facts about {name}: Department: {dept}. State: {state}. "
        f"Coverage: {coverage}. Cashless: {'Yes' if cashless else 'No'}. "
        f"Age group: {age_group}. Income ceiling: {income_limit}."
    )

    # 10. Keep only trailing concise summary facts (exclude previously generated boilerplate chunks)
    generated_prefixes = (
        f"{name} ({sid}) is administered by",
        f"Coverage under {name}:",
        f"Eligibility criteria for {name}:",
        f"Required documents for {name}:",
        f"Conditions and",
        f"Exclusions and procedures NOT covered under {name}:",
        f"How to apply for {name}:",
        f"{name} is a Tamil Nadu state-specific scheme.",
        f"{name} is a Central Government scheme",
        f"Key facts about {name}:",
    )
    for orig in s.get("chunks", []):
        if orig.strip() and not orig.startswith(generated_prefixes) and orig not in chunks:
            chunks.append(orig)

    return chunks

for scheme in schemes:
    scheme["chunks"] = build_rich_chunks(scheme)

with open(SRC, "w", encoding="utf-8") as f:
    json.dump(schemes, f, indent=2, ensure_ascii=False)

total_chunks = sum(len(s["chunks"]) for s in schemes)
print(f"OK: Expanded {len(schemes)} schemes to {total_chunks} total chunks (avg {total_chunks/len(schemes):.1f}/scheme)")
