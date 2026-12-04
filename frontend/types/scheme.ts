// Phase 1: Updated scheme types with multi-document RAG eligibility reasoning

export type EligibilityStatus =
  | "ELIGIBLE"
  | "NOT_ELIGIBLE"
  | "POSSIBLY_ELIGIBLE"
  | "INSUFFICIENT_INFORMATION"
  | "PROFILE_DATA_REQUIRED"
  | "COVERED"
  | "NOT_COVERED"
  | "INFORMATIONAL";

export type CriterionResult = "PASS" | "FAIL" | "UNKNOWN" | "NOT_REQUIRED";

export interface EvidenceSource {
  chunk_id: string;
  document_title: string;          // e.g. "PM-JAY Master Operational Guidelines 2024"
  scheme_id?: string;
  scheme_name?: string;
  government_level?: string;      // "Central Government" or "Tamil Nadu"
  status?: string;                 // "ELIGIBLE", "POSSIBLY_ELIGIBLE", etc.
  match_percentage?: number;       // Criteria match percentage
  relevance_score?: number;        // Contextual relevance score (0-100)
  coverage_amount?: string;
  benefits_summary?: string;
  matched_criteria?: string[];
  pending_criteria?: string[];
  excerpt: string;                 // Relevant text chunk retrieved from ChromaDB
  official_url: string;
  portal_url?: string;
  guidelines_url?: string;
  required_documents?: string[];
  how_to_apply_steps?: string[];
  where_to_apply?: string;
  application_mode?: string;
  helpline?: string;
  page_number?: number;
  relevance_score_float?: number; // 0.0 to 1.0 (for backward compat)
}

export type InformationSource =
  | "USER_PROVIDED_DURING_INTERVIEW"
  | "USER_PROVIDED"
  | "DOCUMENT_VERIFIED"
  | "PROFILE_CONTEXT"
  | "OFFICIAL_RULE"
  | "UNKNOWN";

export interface MissingCriterionItem {
  criterion_id?: string;
  criterionId?: string;
  field_key?: string;
  fieldKey?: string;
  label?: string;
  question?: string;
  input_type?: "MCQ" | "BOOLEAN" | "NUMBER" | "DATE" | "TEXT" | "MULTI_SELECT" | "text" | "currency" | "number" | "select" | string;
  inputType?: string;
  options?: string[];
  status?: "UNKNOWN" | "PROVIDED" | "PASS" | "FAIL" | "NOT_REQUIRED" | string;
  patient_value?: string;
  patientValue?: string;
  source?: InformationSource;
}

export interface EligibilityCriterion {
  criterion_id: string;
  criterion_name: string;          // e.g. "Age Requirement", "Income Limit"
  criterion_result: CriterionResult;
  required?: boolean;              // True if essential for determining eligibility
  patient_value?: string;          // e.g. "72 years old"
  required_value?: string;         // e.g. "70 years and above"
  explanation: string;
  source?: InformationSource;
  field_key?: string;
  question_prompt?: string;
  input_type?: string;
  options?: string[];
  supporting_evidence: EvidenceSource[];
  is_missing_info?: boolean;       // True when patient info is insufficient to evaluate
}

export interface MultiDocEligibilityResult {
  query_id: string;
  consultation_id?: string;
  scheme_id?: string;
  query_type?: "PERSONAL_ELIGIBILITY" | "COVERAGE" | "REQUIREMENTS" | "GENERAL_INFORMATION" | "COVERAGE_QUERY" | "REQUIREMENTS_QUERY" | "MULTI_SCHEME_ELIGIBILITY_QUERY" | string;
  user_question: string;
  interview_state?: "QUESTIONS_REQUIRED" | "COMPLETED" | "INITIAL" | string;
  current_question?: MissingCriterionItem | null;
  progress?: {
    answered: number;
    total_required: number;
  } | null;
  match_percentage?: number | null; // e.g. 100, 80
  relevance_score?: number | null; // Contextual relevance score (0-100)
  overall_status: EligibilityStatus;
  overall_explanation: string;
  criteria_breakdown: EligibilityCriterion[];
  missing_information?: string[];  // List of missing patient data fields needed
  structured_missing_criteria?: MissingCriterionItem[];
  all_evidence_sources: EvidenceSource[];
  profile_complete?: boolean;
  profileComplete?: boolean;
  missing_required_fields?: string[];
  missingRequiredFields?: string[];
  profile_completion_status?: "complete" | "incomplete" | string;
  profileCompletionStatus?: string;
  schemes?: GovernmentScheme[] | Record<string, unknown>[];
  scheme_details?: {
    scheme_id?: string;
    scheme_name?: string;
    official_url?: string;
    portal_url?: string;
    guidelines_url?: string;
    application_mode?: string;
    where_to_apply?: string;
    how_to_apply_steps?: string[];
    required_documents?: string[];
    helpline?: string;
    coverage_amount?: string;
    cashless?: boolean;
  };
  follow_up_suggestions?: string[];
  queried_at: string;              // ISO timestamp
}

export interface SchemeHowToApply {
  application_mode?: string;
  where_to_apply?: string;
  how_to_apply_steps?: string[];
  helpline?: string;
}

export interface GovernmentScheme {
  scheme_id: string;
  scheme_name: string;
  department: string;
  category?: string;
  state?: string;
  cashless?: boolean;
  coverage_amount?: string;
  eligibility: string;
  benefits: string;
  official_url: string;
  portal_url?: string;
  guidelines_url?: string;
  verification_status?: string;
  how_to_apply?: SchemeHowToApply;
  last_updated: string;
  eligibility_criteria?: {
    income_limit_per_annum_inr?: string;
    bpl_or_secc_required?: string;
    age_group?: string;
    target_beneficiaries?: string;
    required_documents?: string[];
  };
  key_covered_conditions?: string[];
  key_exclusions?: string[];
  chunks?: string[];
}

// Kept for backward compat — use MultiDocEligibilityResult for full Phase 1 flow
export interface RetrievedChunk {
  chunk_id: string;
  scheme_id?: string;
  scheme_name: string;
  excerpt: string;
  official_url: string;
  portal_url?: string;
  guidelines_url?: string;
}

export interface SchemeQuery {
  query_id: string;
  profile_id?: string;
  conversation_id?: string;
  scheme_id?: string;
  user_question: string;
  ai_response: string;
  retrieved_chunks: RetrievedChunk[];
  confidence_score: number;
  is_low_confidence?: boolean;
  follow_up_suggestions?: string[]; // Follow-up questions based on query type
  eligibility_result?: MultiDocEligibilityResult; // Phase 1: full decomposed result
  profile_complete?: boolean;
  profileComplete?: boolean;
  missing_required_fields?: string[];
  missingRequiredFields?: string[];
  profile_completion_status?: string;
  profileCompletionStatus?: string;
  schemes?: GovernmentScheme[] | Record<string, unknown>[];
  created_at?: string;
}
