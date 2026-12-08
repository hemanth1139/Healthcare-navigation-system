"""Shared PII scrubbing helpers for documents and external LLM prompts."""

import re


def scrub_pii(text: str) -> str:
    """Redact emails, Aadhaar numbers, phone numbers, and explicit street addresses."""
    if not text:
        return ""
    scrubbed = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL REDACTED]", text)
    # Match 12-digit Aadhaar before general phone regex so Aadhaar isn't swallowed as a phone number
    scrubbed = re.sub(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b", "[AADHAAR REDACTED]", scrubbed)
    scrubbed = re.sub(r"(\+?\d[\d\s\-().]{7,}\d)", "[PHONE REDACTED]", scrubbed)
    scrubbed = re.sub(
        r"(?i)\b(?:patient\s+name|full\s*name|name)\s*:\s*[^\n.;|]+",
        "Patient Name: [REDACTED]",
        scrubbed,
    )
    scrubbed = re.sub(
        r"(?i)\b(?:address|street|residence)\s*:\s*[^\n.;|]+",
        "Address: [REDACTED]",
        scrubbed,
    )
    return scrubbed


def scrub_patient_context_summary(context_summary: str) -> str:
    """Strip direct identifiers (name, phone, email, address) from prompt context."""
    if not context_summary:
        return ""
    return scrub_pii(context_summary).strip()
