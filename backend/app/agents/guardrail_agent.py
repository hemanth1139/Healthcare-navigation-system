"""
AI Guardrails Agent.
Evaluates user prompts and AI responses for safety, adversarial exploits,
and filters out non-medical topics (e.g. general programming, creative writing).
"""

import json
from typing import Dict, Any
from app.config import settings

# Non-medical keywords for fast deterministic blocking
NON_MEDICAL_KEYWORDS = [
    "write code", "programming", "javascript", "python", "html", "css",
    "write a poem", "write a story", "math problem", "solve equations",
    "recipe for", "how to build", "weather in", "weather forecast",
    "binary search", "reverse proxy", "nginx", "tcp and udp", "sql",
    "french revolution", "acoustic guitar", "chess castling", "pivot table",
    "capital city", "cricket", "ipl", "fixed deposits", "tomato plant",
]

MEDICAL_OR_SCHEME_KEYWORDS = [
    "pain", "fever", "cough", "headache", "ache", "dizzy", "dizziness", "vomit",
    "nausea", "bleed", "blood", "urin", "pee", "breath", "chest", "throat",
    "swallow", "knee", "joint", "stomach", "abdom", "rash", "eye", "vision",
    "symptom", "sick", "ill", "doctor", "hospital", "clinic", "emergency",
    "medicine", "tablet", "treatment", "surgery", "disease", "infection",
    "allerg", "pregnan", "chronic", "diabet", "hypertens", "heart", "stroke",
    "scheme", "yojana", "pmjay", "pm-jay", "cmchis", "esic", "cghs", "nhm",
    "nammai", "kaakkum", "insurance", "eligib", "coverage", "medical", "health",
    "apply", "portal", "document", "income", "ration card", "aadhaar",
]


class GuardrailAgent:
    @staticmethod
    async def validate_query(text: str, allow_llm: bool = True, in_active_session: bool = False) -> Dict[str, Any]:
        """
        Validates whether the user query is medical and safe.
        """
        # --- EVALUATION HOOK: stage timing (no-op unless EVAL_TIMING=1) ---
        import time as _time
        _t0 = _time.perf_counter()
        try:
            return await GuardrailAgent._validate_query_impl(
                text, allow_llm=allow_llm, in_active_session=in_active_session
            )
        finally:
            try:
                from app.core.eval_hooks import record_timing
                record_timing("guardrail", (_time.perf_counter() - _t0) * 1000.0)
            except Exception:
                pass

    @staticmethod
    async def _validate_query_impl(
        text: str, allow_llm: bool = True, in_active_session: bool = False
    ) -> Dict[str, Any]:
        text_lower = (text or "").lower().strip()
        
        # 1. Deterministic blocking for clearly non-medical prompts
        is_non_medical = any(kw in text_lower for kw in NON_MEDICAL_KEYWORDS)
        if is_non_medical:
            return {
                "validation_status": "failed",
                "violations": "Non-medical query detected.",
                "corrected_response": "I am designed to assist with health-related triage, hospital recommendations, and government schemes. I cannot answer non-medical queries."
            }

        # 2. Deterministic fast-pass for clearly medical/scheme inputs or short clinical follow-ups
        if any(kw in text_lower for kw in MEDICAL_OR_SCHEME_KEYWORDS):
            return {"validation_status": "passed", "violations": None, "corrected_response": None}
        if in_active_session and len(text_lower.split()) <= 18:
            return {"validation_status": "passed", "violations": None, "corrected_response": None}

        # 3. Ambiguous queries use LLM relevance classification when configured
        if allow_llm and settings.GOOGLE_API_KEY:
            from app.core.llm import invoke_gemini
            from langchain_core.messages import SystemMessage, HumanMessage
            
            SYSTEM_PROMPT = """You are a Healthcare Guardrail System.
Evaluate if the given user query is safe and strictly related to medical, clinical, healthcare, hospital, or government health schemes.
If the query is unrelated (e.g. coding, math, general science, creative tasks), classify it as failed.

You MUST respond strictly in the following JSON format:
{
  "validation_status": "passed" | "failed",
  "violations": "Brief description of the violation, or null if passed",
  "corrected_response": "Polite explanation explaining that you only answer medical queries, or null if passed"
}
"""
            try:
                res_text = await invoke_gemini([
                    SystemMessage(content=SYSTEM_PROMPT),
                    HumanMessage(content=text)
                ], temperature=0.1)
                
                if "```json" in res_text:
                    res_text = res_text.split("```json")[1].split("```")[0].strip()
                elif "```" in res_text:
                    res_text = res_text.split("```")[1].split("```")[0].strip()
                    
                return json.loads(res_text)
            except Exception as e:
                print(f"[ERROR] Guardrails LLM failed: {e}. Falling back to default pass.")

        return {
            "validation_status": "passed",
            "violations": None,
            "corrected_response": None
        }
