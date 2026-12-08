"""
Prediction Service.
Stores merged AI triage + deterministic rule-engine assessment results from
conversational symptom intake. The deterministic clinical rule engine acts as
an independent, non-overridable safety layer.
"""

import json
import logging
import uuid
from typing import List, Dict, Any, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.models.user import User
from app.models.conversation import Conversation
from app.models.prediction import (
    DiseasePrediction,
    SeverityAssessment,
    SpecialistRecommendation,
)
from app.models.profile import PatientProfile
from app.core.exceptions import NotFoundError
from app.services.clinical_safety import (
    evaluate_deterministic_rules,
    merge_assessment_decision,
    rule_engine_has_match,
    rule_engine_is_emergency,
)

logger = logging.getLogger(__name__)


async def _get_profile(db: AsyncSession, user: User) -> PatientProfile:
    result = await db.execute(
        select(PatientProfile).where(PatientProfile.user_id == user.user_id)
    )
    profile = result.scalar_one_or_none()
    if not profile:
        raise NotFoundError("Patient profile")
    return profile


def _safe_json_loads(raw: Optional[str], default: Any) -> Any:
    if not raw:
        return default
    try:
        return json.loads(raw)
    except (TypeError, ValueError):
        return default


def _serialize_prediction(pred: DiseasePrediction) -> Dict[str, Any]:
    """
    Build the full assessment report payload for a persisted prediction.
    Includes deterministic rule-engine metadata, differential diagnoses,
    structured findings, and the merged severity decision.
    """
    vector = _safe_json_loads(pred.symptom_vector, {}) or {}
    if not isinstance(vector, dict):
        vector = {}
    differential = _safe_json_loads(pred.differential_diagnoses, []) or []
    if not isinstance(differential, list):
        differential = []

    severity_assessment = getattr(pred, "severity_assessment", None)
    specialist_rec = getattr(pred, "specialist_recommendation", None)

    return {
        "prediction_id": str(pred.prediction_id),
        "predicted_disease": pred.predicted_disease,
        "confidence_score": float(pred.confidence_score or 0.0),
        "prediction_model": pred.prediction_model,
        "symptoms_used": vector.get("formatted_symptoms", []),
        "triggered_rules": vector.get("triggered_rules", []),
        "primary_symptom": vector.get("primary_symptom"),
        "associated_symptoms": vector.get("associated_symptoms", []),
        "canonical_symptoms": vector.get("canonical_symptoms", []),
        "positive_findings": vector.get("positive_findings", []),
        "negative_findings": vector.get("negative_findings", []),
        "unknown_findings": vector.get("unknown_findings", []),
        "limitations": vector.get("limitations", []),
        "original_complaint": vector.get("original_complaint", ""),
        "qa_history": vector.get("qa_history", []),
        "slots": vector.get("slots") or {},
        "slot_completeness": float(vector.get("slot_completeness") or 0.0),
        "contradictions": vector.get("contradictions") or [],
        "guideline_evidence": vector.get("guideline_evidence") or {},
        "guideline_citations": vector.get("guideline_citations") or [],
        "disclaimer": vector.get("disclaimer", ""),
        "recommended_action": vector.get("recommended_action", ""),
        "differential": differential,
        "rule_engine": vector.get("rule_engine"),
        "assessment_source": vector.get("assessment_source"),
        "severity": {
            "severity": severity_assessment.severity if severity_assessment else "routine",
            "urgency_level": severity_assessment.urgency_level if severity_assessment else "ROUTINE",
            "emergency_flag": bool(severity_assessment.emergency_flag) if severity_assessment else False,
            "explanation": severity_assessment.explanation if severity_assessment else "",
        },
        "specialist": {
            "specialist": specialist_rec.specialist if specialist_rec else "",
            "reason": specialist_rec.reason if specialist_rec else "",
        },
        "predicted_at": pred.predicted_at.isoformat() if pred.predicted_at else None,
    }


class PredictionService:

    @staticmethod
    async def run_prediction(
        db: AsyncSession,
        user: User,
        conversation_id: uuid.UUID,
        symptoms: List[str],
        cumulative_metadata: Optional[Dict[str, Any]] = None,
        assessment_severity: Optional[str] = None,
        specialists: Optional[List[str]] = None,
        assessment_message: Optional[str] = None,
        rule_assessment: Optional[Dict[str, Any]] = None,
        llm_is_emergency: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """
        Stores the merged assessment: deterministic clinical rule engine
        (safety layer) + AI triage severity/specialist output.

        Deterministic emergencies can never be downgraded by the LLM/FSM.
        A failed rule-engine run is logged and preserved as status="error" —
        it is never treated as a safety clearance.
        """
        profile = await _get_profile(db, user)

        # Verify the conversation belongs to this user
        conv_result = await db.execute(
            select(Conversation).where(
                Conversation.conversation_id == conversation_id,
                Conversation.profile_id == profile.profile_id,
            )
        )
        conv = conv_result.scalar_one_or_none()
        if not conv:
            raise NotFoundError("Conversation")

        # Build patient context summary if available
        from app.services.profile_service import ProfileService
        ctx = await ProfileService.get_patient_context(db, user.user_id)
        patient_context_summary = ctx.get("context_summary", "")

        # Check if a prediction already exists for this conversation (Idempotency)
        existing_pred_res = await db.execute(
            select(DiseasePrediction)
            .where(DiseasePrediction.conversation_id == conversation_id)
            .options(
                selectinload(DiseasePrediction.severity_assessment),
                selectinload(DiseasePrediction.specialist_recommendation),
            )
        )
        disease_pred = existing_pred_res.scalar_one_or_none()

        # Format symptoms
        from app.ml.rule_based_predictor import normalize_symptom_list, format_symptom_title
        canonical_list = normalize_symptom_list(symptoms)
        primary_sym = cumulative_metadata.get("primary_symptom") if cumulative_metadata else (
            format_symptom_title(canonical_list[0]) if canonical_list else "General Discomfort"
        )
        formatted_list = cumulative_metadata.get("formatted_symptoms") if cumulative_metadata else (
            [format_symptom_title(s) for s in canonical_list]
        )

        # ── Deterministic rule engine (independent safety layer) ────────────
        if rule_assessment is None:
            rule_assessment = evaluate_deterministic_rules(symptoms, cumulative_metadata, patient_context=ctx)
        rule_status = rule_assessment.get("status", "error")
        rule_result = rule_assessment.get("result") if rule_status == "ok" else None
        rule_result = rule_result if isinstance(rule_result, dict) else None
        rule_matched = rule_engine_has_match(rule_assessment)
        rule_emergency = rule_engine_is_emergency(rule_assessment)

        # ── Central emergency decision merge (rules > LLM, never downgraded) ──
        decision = merge_assessment_decision(
            rule_assessment,
            llm_is_emergency=llm_is_emergency,
            llm_severity=assessment_severity,
        )
        severity_value = decision["severity"]
        urgency_tier = decision["urgency_tier"]
        emergency_flag = decision["emergency_flag"]

        if rule_status == "error":
            logger.warning(
                "[SAFETY] action=rule_engine_unavailable prediction_path=run_prediction "
                "conversation_id=%s error=%s",
                conversation_id,
                rule_assessment.get("error"),
            )

        # ── Disease label & confidence come from the deterministic engine ────
        # when it produced a real differential match; otherwise the record stays
        # an AI assessment without invented confidence.
        if rule_matched and rule_result:
            predicted_disease = rule_result.get("predicted_disease") or "AI Symptom Assessment"
            confidence_score = float(rule_result.get("confidence_score") or 0.0)
            prediction_model = rule_result.get("prediction_model") or "Clinical Decision Rule Engine v2.5"
            triggered_rules = list(rule_result.get("triggered_rules") or [])
            differential_list = list(rule_result.get("differential") or [])
        else:
            predicted_disease = "AI Symptom Assessment"
            confidence_score = 0.0
            prediction_model = "AI_Triage_Agent"
            triggered_rules = []
            differential_list = []

        rule_engine_meta = {
            "status": rule_status,
            "error": rule_assessment.get("error"),
            "urgency_tier": (rule_result or {}).get("urgency_tier"),
            "emergency_flag": (rule_result or {}).get("emergency_flag"),
            "predicted_disease": (rule_result or {}).get("predicted_disease"),
            "confidence_score": (rule_result or {}).get("confidence_score"),
            "severity_source": decision.get("severity_source"),
        }

        positive_findings = cumulative_metadata.get("positive_findings", formatted_list) if cumulative_metadata else formatted_list
        negative_findings = cumulative_metadata.get("negative_findings", []) if cumulative_metadata else []
        unknown_findings = cumulative_metadata.get("unknown_findings", []) if cumulative_metadata else []
        limitations = cumulative_metadata.get("limitations", []) if cumulative_metadata else []
        original_complaint = cumulative_metadata.get("original_complaint", "") if cumulative_metadata else ""
        qa_history = cumulative_metadata.get("qa_history", []) if cumulative_metadata else []

        disclaimer = (rule_result or {}).get("disclaimer") or (
            "Clinical Triage Notice: This assessment provides structured triage navigation based on reported findings. "
            "It does not constitute a formal medical diagnosis. Differential conditions listed are possible explanations "
            "only — not confirmed diagnoses. If symptoms worsen or severe signs emerge, seek immediate medical care."
        )
        recommended_action = (rule_result or {}).get("recommended_action") or ""

        # Query I_guide clinical guidelines driven by structured symptom state V_t
        guideline_res: Dict[str, Any] = {}
        try:
            from app.rag.pipeline import RAGPipeline
            guideline_state = {
                "primary_symptom": primary_sym,
                "canonical_symptoms": canonical_list,
                "all_symptoms": canonical_list,
                "slots": (cumulative_metadata or {}).get("slots") or {},
                "negative_findings": negative_findings,
                "unknown_findings": unknown_findings,
                "predicted_disease": predicted_disease,
                "urgency_tier": urgency_tier,
            }
            guideline_res = await RAGPipeline.query_clinical_guidelines(
                symptom_state=guideline_state,
                patient_context=ctx,
                k=5,
                use_llm=False,
            )
        except Exception as g_exc:
            logger.warning("[PREDICTION] Guideline RAG lookup skipped/failed: %s", g_exc)
            guideline_res = {"status": "error", "abstained": True, "citations": [], "summary": ""}

        guideline_citations = list(guideline_res.get("citations") or [])
        guideline_summary = (guideline_res.get("summary") or "").strip() if not guideline_res.get("abstained") else ""

        # Compose explanation: LLM narrative + deterministic rationale + cited guideline evidence.
        explanation_parts = []
        if assessment_message:
            explanation_parts.append(assessment_message)
        if rule_result:
            if rule_result.get("explanation"):
                explanation_parts.append(rule_result["explanation"])
            if rule_result.get("recommended_action"):
                explanation_parts.append(rule_result["recommended_action"])
        if guideline_summary:
            explanation_parts.append(guideline_summary)
        if emergency_flag and not any("112" in p or "108" in p for p in explanation_parts):
            explanation_parts.append("Call 112 or 108 now. Do not drive yourself or travel alone if you feel unwell.")
        severity_explanation = " ".join(dict.fromkeys(explanation_parts)).strip() or (
            "AI-based symptom assessment completed. Please consult a healthcare provider for proper evaluation."
        )

        symptom_vector_payload = {
            "primary_symptom": primary_sym,
            "associated_symptoms": formatted_list[1:] if len(formatted_list) > 1 else [],
            "raw_symptoms": symptoms,
            "canonical_symptoms": canonical_list,
            "formatted_symptoms": formatted_list,
            "triggered_rules": triggered_rules,
            "positive_findings": positive_findings,
            "negative_findings": negative_findings,
            "unknown_findings": unknown_findings,
            "limitations": limitations,
            "original_complaint": original_complaint,
            "qa_history": qa_history,
            "slots": (cumulative_metadata or {}).get("slots") or {},
            "slot_completeness": float((cumulative_metadata or {}).get("slot_completeness") or 0.0),
            "contradictions": list((cumulative_metadata or {}).get("contradictions") or []),
            "guideline_evidence": {
                "status": guideline_res.get("status"),
                "c_ret": guideline_res.get("c_ret"),
                "abstained": guideline_res.get("abstained", True),
                "query_used": guideline_res.get("query_used", ""),
                "summary": guideline_summary,
            },
            "guideline_citations": guideline_citations,
            "disclaimer": disclaimer,
            "recommended_action": recommended_action,
            "rule_engine": rule_engine_meta,
            "assessment_source": decision.get("severity_source"),
        }

        # Create or update prediction with merged assessment data
        if not disease_pred:
            disease_pred = DiseasePrediction(
                conversation_id=conversation_id,
                predicted_disease=predicted_disease,
                confidence_score=confidence_score,
                prediction_model=prediction_model,
                symptom_vector=json.dumps(symptom_vector_payload),
                differential_diagnoses=json.dumps(differential_list),
            )
            db.add(disease_pred)
            await db.flush()
        else:
            # Update existing prediction
            disease_pred.predicted_disease = predicted_disease
            disease_pred.confidence_score = confidence_score
            disease_pred.prediction_model = prediction_model
            disease_pred.symptom_vector = json.dumps(symptom_vector_payload)
            disease_pred.differential_diagnoses = json.dumps(differential_list)

        # Specialist: deterministic engine specialist when it produced a match;
        # emergency always resolves to an emergency-capable specialty.
        specialist_names = [str(name).strip() for name in (specialists or []) if str(name).strip()]
        if emergency_flag:
            if rule_emergency and rule_result and rule_result.get("specialist"):
                specialist_name = str(rule_result["specialist"])
            else:
                specialist_name = ", ".join(specialist_names[:3]) or "Emergency Department"
        elif rule_matched and rule_result and rule_result.get("specialist"):
            specialist_name = str(rule_result["specialist"])
        else:
            specialist_name = ", ".join(specialist_names[:3]) or "General Physician"

        specialist_reason = assessment_message or (
            (rule_result or {}).get("explanation")
            or "A General Physician can assess your symptoms and refer you to a specialist if needed."
        )

        # Create or update severity assessment
        sev_res = await db.execute(
            select(SeverityAssessment).where(SeverityAssessment.prediction_id == disease_pred.prediction_id)
        )
        severity = sev_res.scalar_one_or_none()

        if not severity:
            severity = SeverityAssessment(
                prediction_id=disease_pred.prediction_id,
                severity=severity_value,
                urgency_level=urgency_tier,
                emergency_flag=emergency_flag,
                explanation=severity_explanation,
            )
            db.add(severity)
        else:
            severity.severity = severity_value
            severity.urgency_level = urgency_tier
            severity.emergency_flag = emergency_flag
            severity.explanation = severity_explanation

        # Create or update specialist recommendation
        spec_res = await db.execute(
            select(SpecialistRecommendation).where(SpecialistRecommendation.prediction_id == disease_pred.prediction_id)
        )
        specialist = spec_res.scalar_one_or_none()

        if not specialist:
            specialist = SpecialistRecommendation(
                prediction_id=disease_pred.prediction_id,
                specialist=specialist_name,
                reason=specialist_reason,
            )
            db.add(specialist)
        else:
            specialist.specialist = specialist_name
            specialist.reason = specialist_reason

        await db.commit()

        return {
            "prediction_id": str(disease_pred.prediction_id),
            "predicted_disease": predicted_disease,
            "confidence_score": confidence_score,
            "prediction_model": prediction_model,
            "symptoms_used": formatted_list,
            "triggered_rules": triggered_rules,
            "primary_symptom": primary_sym,
            "associated_symptoms": formatted_list[1:] if len(formatted_list) > 1 else [],
            "canonical_symptoms": canonical_list,
            "positive_findings": positive_findings,
            "negative_findings": negative_findings,
            "unknown_findings": unknown_findings,
            "limitations": limitations,
            "original_complaint": original_complaint,
            "qa_history": qa_history,
            "slots": (cumulative_metadata or {}).get("slots") or {},
            "slot_completeness": float((cumulative_metadata or {}).get("slot_completeness") or 0.0),
            "contradictions": list((cumulative_metadata or {}).get("contradictions") or []),
            "guideline_evidence": symptom_vector_payload["guideline_evidence"],
            "guideline_citations": guideline_citations,
            "disclaimer": disclaimer,
            "recommended_action": recommended_action,
            "differential": differential_list,
            "rule_engine": rule_engine_meta,
            "assessment_source": decision.get("severity_source"),
            "severity": {
                "severity": severity_value,
                "urgency_level": urgency_tier,
                "emergency_flag": emergency_flag,
                "explanation": severity_explanation,
            },
            "specialist": {
                "specialist": specialist_name,
                "reason": specialist_reason,
            },
            "predicted_at": disease_pred.predicted_at.isoformat() if disease_pred.predicted_at else None,
        }

    @staticmethod
    async def get_prediction_by_conversation(
        db: AsyncSession,
        user: User,
        conversation_id: uuid.UUID,
    ) -> Optional[Dict[str, Any]]:
        """Retrieve prediction by conversation ID."""
        profile = await _get_profile(db, user)

        result = await db.execute(
            select(DiseasePrediction)
            .where(
                DiseasePrediction.conversation_id == conversation_id,
            )
            .options(
                selectinload(DiseasePrediction.severity_assessment),
                selectinload(DiseasePrediction.specialist_recommendation),
            )
        )
        pred = result.scalar_one_or_none()

        if not pred:
            return None

        return _serialize_prediction(pred)

    @staticmethod
    async def get_prediction_by_id(
        db: AsyncSession,
        user: User,
        prediction_id: uuid.UUID,
    ) -> Optional[Dict[str, Any]]:
        """Retrieve prediction by prediction_id with user ownership verification."""
        profile = await _get_profile(db, user)

        # Join with conversation to verify user ownership
        result = await db.execute(
            select(DiseasePrediction)
            .join(Conversation, DiseasePrediction.conversation_id == Conversation.conversation_id)
            .where(
                DiseasePrediction.prediction_id == prediction_id,
                Conversation.profile_id == profile.profile_id,
            )
            .options(
                selectinload(DiseasePrediction.severity_assessment),
                selectinload(DiseasePrediction.specialist_recommendation),
            )
        )
        pred = result.scalar_one_or_none()

        if not pred:
            return None

        return _serialize_prediction(pred)
