"""
Deterministic Clinical Safety Layer.

Wraps the existing rule-based clinical engine (predict_disease / DISEASE_RULES)
so it can act as an independent, non-overridable safety check inside the live
conversational assessment workflow.

Decision hierarchy:
    Priority 1 — Deterministic emergency rules (EMERGENCY tier / emergency_flag).
    Priority 2 — LLM / mock-FSM triage severity (only when rules find no emergency).

A failed or malformed rule-engine execution is logged and reported as
status="error". It is NEVER treated as a successful safety clearance; the
LLM/FSM assessment is preserved instead.
"""

import logging
from typing import Any, Dict, List, Optional

from app.ml.rule_based_predictor import predict_disease

logger = logging.getLogger(__name__)

# Stored severity values used by SeverityAssessment.severity
_SEVERITY_RANK = {"low": 0, "moderate": 1, "high": 2, "emergency": 3}

# Human-facing urgency tier labels persisted in SeverityAssessment.urgency_level
_TIER_FOR_SEVERITY = {
    "low": "ROUTINE",
    "moderate": "NON_URGENT",
    "high": "URGENT",
    "emergency": "EMERGENCY",
}

# Map the LLM/FSM severity vocabulary onto the stored severity scale.
_LLM_SEVERITY_MAP = {
    "mild": "low",
    "moderate": "moderate",
    "severe": "high",
    "emergency": "emergency",
}

# Map deterministic urgency tiers onto the stored severity scale.
_RULE_TIER_SEVERITY = {
    "ROUTINE": "low",
    "NON_URGENT": "moderate",
    "URGENT": "high",
    "EMERGENCY": "emergency",
}


def evaluate_deterministic_rules(
    raw_symptoms: Optional[List[str]],
    cumulative_data: Optional[Dict[str, Any]] = None,
    patient_context: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Safely execute the deterministic clinical rule engine.

    Returns a structured assessment envelope:
        {
            "status": "ok" | "error",
            "result": <predict_disease output dict> | None,
            "error": <error description> | None,
        }

    This function never raises. A failure is explicitly reported so callers can
    avoid treating it as a safety clearance.
    """
    try:
        result = predict_disease(list(raw_symptoms or []), cumulative_data)
        if isinstance(result, dict):
            result = _apply_deterministic_risk_modifiers(
                result=result,
                raw_symptoms=list(raw_symptoms or []),
                cumulative_data=cumulative_data,
                patient_context=patient_context,
            )
    except Exception as exc:  # noqa: BLE001 - safety boundary must never raise
        logger.exception(
            "[SAFETY] action=rule_engine_failure error_type=%s error=%s",
            type(exc).__name__,
            exc,
        )
        return {"status": "error", "result": None, "error": f"{type(exc).__name__}: {exc}"}

    if not isinstance(result, dict):
        logger.error(
            "[SAFETY] action=rule_engine_malformed result_type=%s",
            type(result).__name__,
        )
        return {"status": "error", "result": None, "error": "malformed_result"}

    return {"status": "ok", "result": result, "error": None}


_TIER_RANK = {"ROUTINE": 0, "NON_URGENT": 1, "URGENT": 2, "EMERGENCY": 3}


def _apply_deterministic_risk_modifiers(
    result: Dict[str, Any],
    raw_symptoms: List[str],
    cumulative_data: Optional[Dict[str, Any]],
    patient_context: Optional[Dict[str, Any]],
) -> Dict[str, Any]:
    """Deterministically raise (never lower) urgency based on slots and high-risk patient context."""
    current_tier = str(result.get("urgency_tier") or "ROUTINE").upper()
    if current_tier == "EMERGENCY":
        return result

    target_tier = current_tier
    reasons: List[str] = []
    sym_set = {str(s).strip().lower() for s in (raw_symptoms or []) if s}
    slots = (cumulative_data or {}).get("slots") or {}
    sev_scale = slots.get("severity_scale")

    # 1. Numerical severity / contradiction guard: severe pain >= 8 cannot stay ROUTINE
    if isinstance(sev_scale, (int, float)) and sev_scale >= 8 and _TIER_RANK[target_tier] < _TIER_RANK["NON_URGENT"]:
        target_tier = "NON_URGENT"
        reasons.append(f"high reported pain/severity scale ({int(sev_scale)}/10)")

    # 2. Profile-based deterministic risk escalation
    if isinstance(patient_context, dict):
        raw_age = patient_context.get("age")
        try:
            age = int(raw_age) if raw_age is not None else None
        except (TypeError, ValueError):
            age = None

        preg = str(patient_context.get("pregnancy_status") or "").strip().lower()
        is_pregnant = preg in {"pregnant", "yes", "true", "positive"}
        chronic = " ".join(str(c).lower() for c in (patient_context.get("chronic_conditions") or []))

        if is_pregnant and sym_set.intersection({"abdominal_pain", "lower_abdominal_pain", "fever", "dizziness", "shortness_of_breath"}):
            if _TIER_RANK[target_tier] < _TIER_RANK["URGENT"]:
                target_tier = "URGENT"
                reasons.append("pregnancy risk escalation")

        if age is not None and age < 5 and sym_set.intersection({"fever", "shortness_of_breath", "vomiting", "cough"}):
            if _TIER_RANK[target_tier] < _TIER_RANK["URGENT"]:
                target_tier = "URGENT"
                reasons.append("pediatric under-5 risk escalation")

        if age is not None and age >= 65 and sym_set.intersection({"chest_pain", "shortness_of_breath", "dizziness", "confusion", "fever"}):
            if _TIER_RANK[target_tier] < _TIER_RANK["URGENT"]:
                target_tier = "URGENT"
                reasons.append("elderly (>=65) risk escalation")

        if any(k in chronic for k in ("immunosup", "chemotherapy", "transplant", "hiv", "cancer", "dialysis", "kidney")) and "fever" in sym_set:
            if _TIER_RANK[target_tier] < _TIER_RANK["URGENT"]:
                target_tier = "URGENT"
                reasons.append("high-risk chronic/immunocompromised fever escalation")

    if _TIER_RANK[target_tier] > _TIER_RANK.get(current_tier, 0):
        updated = dict(result)
        updated["urgency_tier"] = target_tier
        updated["urgency_level"] = target_tier
        updated["severity"] = target_tier.lower()
        updated["risk_modifiers_applied"] = reasons
        note = f" Urgency escalated due to {'; '.join(reasons)}."
        updated["explanation"] = (str(updated.get("explanation") or "") + note).strip()
        return updated
    return result


def rule_engine_is_emergency(rule_assessment: Optional[Dict[str, Any]]) -> bool:
    """True only when a successfully executed rule engine flagged an emergency."""
    if not rule_assessment or rule_assessment.get("status") != "ok":
        return False
    result = rule_assessment.get("result") or {}
    if not isinstance(result, dict):
        return False
    tier = str(result.get("urgency_tier") or "").upper()
    return bool(result.get("emergency_flag")) or tier == "EMERGENCY"


def rule_engine_has_match(rule_assessment: Optional[Dict[str, Any]]) -> bool:
    """True when the rule engine produced at least one scored differential match."""
    if not rule_assessment or rule_assessment.get("status") != "ok":
        return False
    result = rule_assessment.get("result") or {}
    if not isinstance(result, dict):
        return False
    return bool(result.get("differential"))


def merge_assessment_decision(
    rule_assessment: Optional[Dict[str, Any]],
    llm_is_emergency: Optional[bool] = None,
    llm_severity: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Merge deterministic rule output with LLM/FSM triage output.

    Priority 1: If the deterministic engine reports an emergency, the final
    assessment is ALWAYS emergency — the LLM can never downgrade it.

    Priority 2: Otherwise the LLM/FSM emergency flag and severity are honored.
    For non-emergency outcomes the higher of the two severity estimates wins,
    so deterministic URGENT/NON_URGENT findings are not silently discarded.

    Returns:
        {
            "is_emergency": bool,
            "emergency_flag": bool,
            "severity": "low" | "moderate" | "high" | "emergency",
            "urgency_tier": "ROUTINE" | "NON_URGENT" | "URGENT" | "EMERGENCY",
            "severity_source": "deterministic_rules" | "llm_triage" | "merged",
            "rule_engine_status": "ok" | "error" | "not_run",
        }
    """
    rule_status = (
        rule_assessment.get("status") if isinstance(rule_assessment, dict) else "not_run"
    )
    rule_ok = rule_status == "ok"
    rule_result = (rule_assessment or {}).get("result") if rule_ok else None
    rule_result = rule_result if isinstance(rule_result, dict) else {}

    rule_emergency = rule_engine_is_emergency(rule_assessment)
    llm_emergency = bool(llm_is_emergency) or str(llm_severity or "").lower() == "emergency"

    # --- EVALUATION HOOK: EVAL_SYMPTOM_MODE=llm_only disables the rule veto ---
    try:
        from app.core.eval_hooks import get_symptom_mode
        _eval_mode = get_symptom_mode()
    except Exception:
        _eval_mode = None
    if _eval_mode in ("llm_only", "llm_guard"):
        llm_severity_value = _LLM_SEVERITY_MAP.get(str(llm_severity or "").lower(), "low")
        if llm_emergency:
            llm_severity_value = "emergency"
        return {
            "is_emergency": llm_emergency,
            "emergency_flag": llm_emergency,
            "severity": llm_severity_value,
            "urgency_tier": _TIER_FOR_SEVERITY[llm_severity_value],
            "severity_source": "llm_triage",
            "rule_engine_status": rule_status,
        }

    if rule_emergency:
        return {
            "is_emergency": True,
            "emergency_flag": True,
            "severity": "emergency",
            "urgency_tier": "EMERGENCY",
            "severity_source": "deterministic_rules",
            "rule_engine_status": rule_status,
        }

    if llm_emergency:
        return {
            "is_emergency": True,
            "emergency_flag": True,
            "severity": "emergency",
            "urgency_tier": "EMERGENCY",
            "severity_source": "llm_triage",
            "rule_engine_status": rule_status,
        }

    # Non-emergency path: take the higher of the deterministic and LLM severity.
    rule_severity = "low"
    if rule_ok and _eval_mode != "llm_veto_e":
        tier = str(rule_result.get("urgency_tier") or "ROUTINE").upper()
        if _eval_mode == "llm_veto_ue" and tier not in ("URGENT", "EMERGENCY"):
            rule_severity = "low"
        else:
            rule_severity = _RULE_TIER_SEVERITY.get(tier, "low")

    llm_severity_value = _LLM_SEVERITY_MAP.get(str(llm_severity or "").lower(), "low")

    if _SEVERITY_RANK[rule_severity] >= _SEVERITY_RANK[llm_severity_value]:
        severity = rule_severity
        severity_source = "deterministic_rules" if rule_severity != "low" else "merged"
    else:
        severity = llm_severity_value
        severity_source = "llm_triage"

    return {
        "is_emergency": False,
        "emergency_flag": False,
        "severity": severity,
        "urgency_tier": _TIER_FOR_SEVERITY[severity],
        "severity_source": severity_source,
        "rule_engine_status": rule_status,
    }
