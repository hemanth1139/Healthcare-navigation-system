# E3 Faithfulness Blind Human Review Sheet

Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the
full generator context shown beneath it (retrieved chunks with chunk_ids, verified application/website record,
patient details, and rule-based result/criteria breakdown when present). Fill `human_label:` with one of:
`ENTAILED`, `NOT_ENTAILED`, or `UNVERIFIABLE_ABSENCE`.
(Automated judge verdicts and added-detail tags are strictly omitted for blind review.)

## F01 (claim_id: `F01`, answer_id: `V081`)
**Claim:** The scheme explicitly excludes routine OPD treatments outside of approved packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does AB-PMJAY cover ENT emergency airway treatment and hospitalization? (Symptoms: Throat Pain, Scratchiness; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (top 5):
1. [chk_1_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
3. [chk_3_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Exclusions and procedures NOT covered under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Exclusions and procedures NOT covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
5. [chk_5_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://nha.gov.in/PM-JAY
- Application Portal: https://beneficiary.nha.gov.in/
- Guidelines URL: https://pmjay.gov.in/
- Application Mode: Online Self-Verification / CSC / Empanelled Hospital Desk
- Where to Apply: AB-PMJAY Beneficiary Portal (beneficiary.nha.gov.in), Common Service Centre (CSC), or Ayushman Mitra desk at any empanelled hospital
- Required Documents: Aadhaar or approved identity proof, Ration card / family card where applicable, Ayushman beneficiary record / card
- Helpline: 14555 / 1800-11-4477
- Application Steps:
  1. Check your eligibility online at https://beneficiary.nha.gov.in/ using your mobile number, Aadhaar, or ration card / SECC details.
  2. If listed, complete Aadhaar e-KYC online or at an Ayushman Mitra / CSC kiosk to generate your Ayushman Card.
  3. Present your Ayushman Card and Aadhaar/ID proof at an empanelled public or private hospital for cashless admission.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F02 (claim_id: `F02`, answer_id: `V014`)
**Claim:** Because specific neurology or stroke procedures are not explicitly detailed in the provided excerpts, patients should verify specific inclusions and exclusions directly with the CMCHIS authority or the CMCHIS Liaison Officer at an empanelled hospital before treatment.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache, Sudden Severe Thunderclap Headache, Vomiting; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F03 (claim_id: `F03`, answer_id: `V002`)
**Claim:** Step 2: Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover? (Symptoms: Dizziness, Chest Pain, Shortness of Breath; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)
- Eligibility status: ELIGIBLE
- Criteria match: 100%
- Deterministic summary prefix: Congratulations! Based on your verified details, you satisfy all core eligibility criteria for **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)** (100% Criteria Match).
CRITERIA BREAKDOWN:
- Result: PASS; criterion: State Residency; requirement: Resident of Tamil Nadu; patient detail: Tamil Nadu; rule explanation: Resident of Tamil Nadu. Eligible for this Tamil Nadu scheme.
- Result: PASS; criterion: Income / Socio-Economic Category; requirement: Less than ₹120000 per family per year under existing eligibility documentation; patient detail: ₹90,000 / year; rule explanation: Official income rule: Less than ₹120000 per family per year under existing eligibility documentation.
```

human_label: 

## F04 (claim_id: `F04`, answer_id: `V036`)
**Claim:** The official guidelines explicitly list "Surgery and trauma care" and "Accident injuries" as covered conditions and services.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery? (Symptoms: Trauma / Injury, Inability to Bear Weight, Swelling; Urgency: ROUTINE)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Nammai Kaakkum 48 (top 5):
1. [chk_1_scheme] (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
3. [chk_3_scheme] (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. [chk_5_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.tn.gov.in/
- Application Mode: Immediate Emergency Hospitalization (No Prior Card Required)
- Where to Apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu
- Required Documents: Identity proof where available, Accident or emergency record, Hospital admission and treatment records
- Helpline: 108 / 1800-425-3993
- Application Steps:
  1. In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital.
  2. Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval.
  3. Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F05 (claim_id: `F05`, answer_id: `V030`)
**Claim:** The hospital emergency desk registers the trauma or accident case immediately without demanding upfront payment or pre-approval.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery? (Symptoms: Swelling, Inability to Bear Weight, Joint Warmth / Redness; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Nammai Kaakkum 48 (top 5):
1. [chk_1_scheme] (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
4. [chk_4_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. [chk_5_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.tn.gov.in/
- Application Mode: Immediate Emergency Hospitalization (No Prior Card Required)
- Where to Apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu
- Required Documents: Identity proof where available, Accident or emergency record, Hospital admission and treatment records
- Helpline: 108 / 1800-425-3993
- Application Steps:
  1. In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital.
  2. Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval.
  3. Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F06 (claim_id: `F06`, answer_id: `V028`)
**Claim:** Coverage limits up to ₹25 lakh per eligible family per year.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Burning Urination, Fever, Flank Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F07 (claim_id: `F07`, answer_id: `V017`)
**Claim:** Coverage is up to ₹25 lakh per eligible family per year, announced in August 2026, with implementation ongoing.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Stiff Neck, Fever, Vomiting; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F08 (claim_id: `F08`, answer_id: `V013`)
**Claim:** Exclusions include routine OPD outside packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache, Sudden Severe Thunderclap Headache, Dizziness; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F09 (claim_id: `F09`, answer_id: `V088`)
**Claim:** Coverage for Urology and Kidney Treatment: The provided official excerpts do not specifically name "urology procedures" or "kidney treatment." However, the scheme covers secondary and tertiary hospitalization, major surgeries, and treatments provided at empanelled or government hospitals.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Nausea, Stomach Pain, Back Pain; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F10 (claim_id: `F10`, answer_id: `V073`)
**Claim:** Exclusions include routine OPD outside packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F11 (claim_id: `F11`, answer_id: `V009`)
**Claim:** The scheme covers secondary and tertiary hospitalization, major surgeries, and offers cashless hospitalization for eligible Tamil Nadu resident families at empanelled or government hospitals.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: My Speech Suddenly Became Garbled And My Mouth Is Drooping On The Right.; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F12 (claim_id: `F12`, answer_id: `V077`)
**Claim:** Patients should verify specific exclusions with the scheme authority before treatment.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F13 (claim_id: `F13`, answer_id: `V056`)
**Claim:** Benefits/Coverage: Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Covers secondary and tertiary hospitalization, major surgeries, oncology, and cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
What coverage does AB-PMJAY provide for respiratory hospitalization and pneumonia? (Symptoms: Cough, Throat Pain, Fatigue; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (top 5):
1. [chk_1_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
3. [chk_3_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
5. [chk_5_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) is a Central Government scheme available across all States and Union Territories of India. Implementation may vary by state. Check with local health authorities for state-specific enrollment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://nha.gov.in/PM-JAY
- Application Portal: https://beneficiary.nha.gov.in/
- Guidelines URL: https://pmjay.gov.in/
- Application Mode: Online Self-Verification / CSC / Empanelled Hospital Desk
- Where to Apply: AB-PMJAY Beneficiary Portal (beneficiary.nha.gov.in), Common Service Centre (CSC), or Ayushman Mitra desk at any empanelled hospital
- Required Documents: Aadhaar or approved identity proof, Ration card / family card where applicable, Ayushman beneficiary record / card
- Helpline: 14555 / 1800-11-4477
- Application Steps:
  1. Check your eligibility online at https://beneficiary.nha.gov.in/ using your mobile number, Aadhaar, or ration card / SECC details.
  2. If listed, complete Aadhaar e-KYC online or at an Ayushman Mitra / CSC kiosk to generate your Ayushman Card.
  3. Present your Ayushman Card and Aadhaar/ID proof at an empanelled public or private hospital for cashless admission.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)
- Eligibility status: NOT_ELIGIBLE
- Criteria match: 0%
- Deterministic summary prefix: You are not eligible for **Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)** because the following required criteria were not met: Income / Socio-Economic Category.
CRITERIA BREAKDOWN:
- Result: FAIL; criterion: Income / Socio-Economic Category; requirement: Primarily SECC 2011 and other notified categories; no single universal income ceiling; patient detail: ₹90,000 / year; rule explanation: Official income rule: Primarily SECC 2011 and other notified categories; no single universal income ceiling.
```

human_label: 

## F14 (claim_id: `F14`, answer_id: `V003`)
**Claim:** Official Website / Portal: https://www.cmchistn.com/

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover? (Symptoms: Nausea, Sweating, Chest Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)
- Eligibility status: ELIGIBLE
- Criteria match: 100%
- Deterministic summary prefix: Congratulations! Based on your verified details, you satisfy all core eligibility criteria for **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)** (100% Criteria Match).
CRITERIA BREAKDOWN:
- Result: PASS; criterion: State Residency; requirement: Resident of Tamil Nadu; patient detail: Tamil Nadu; rule explanation: Resident of Tamil Nadu. Eligible for this Tamil Nadu scheme.
- Result: PASS; criterion: Income / Socio-Economic Category; requirement: Less than ₹120000 per family per year under existing eligibility documentation; patient detail: ₹90,000 / year; rule explanation: Official income rule: Less than ₹120000 per family per year under existing eligibility documentation.
```

human_label: 

## F15 (claim_id: `F15`, answer_id: `V003`)
**Claim:** Coverage is up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing).

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover? (Symptoms: Nausea, Sweating, Chest Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)
- Eligibility status: ELIGIBLE
- Criteria match: 100%
- Deterministic summary prefix: Congratulations! Based on your verified details, you satisfy all core eligibility criteria for **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)** (100% Criteria Match).
CRITERIA BREAKDOWN:
- Result: PASS; criterion: State Residency; requirement: Resident of Tamil Nadu; patient detail: Tamil Nadu; rule explanation: Resident of Tamil Nadu. Eligible for this Tamil Nadu scheme.
- Result: PASS; criterion: Income / Socio-Economic Category; requirement: Less than ₹120000 per family per year under existing eligibility documentation; patient detail: ₹90,000 / year; rule explanation: Official income rule: Less than ₹120000 per family per year under existing eligibility documentation.
```

human_label: 

## F16 (claim_id: `F16`, answer_id: `V009`)
**Claim:** The provided records do not contain information regarding PM-JAY; therefore, only CMCHIS details are discussed.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: My Speech Suddenly Became Garbled And My Mouth Is Drooping On The Right.; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F17 (claim_id: `F17`, answer_id: `V028`)
**Claim:** Scheme discussed: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS).

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Burning Urination, Fever, Flank Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F18 (claim_id: `F18`, answer_id: `V029`)
**Claim:** Exclusions: routine OPD outside packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Blood in Urine, Fever, Difficulty Urinating; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F19 (claim_id: `F19`, answer_id: `V069`)
**Claim:** The scheme is implemented in all states, including Tamil Nadu

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
What public health services are covered under National Health Mission (NHM)? (Symptoms: Fatigue, Body Aches; Urgency: ROUTINE)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR National Health Mission (NHM) (top 5):
1. [chk_1_scheme] (National Health Mission (NHM)): Conditions and services covered under National Health Mission (NHM): Maternal and child health; Immunization; Communicable diseases; Non-communicable diseases; Public primary healthcare. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (National Health Mission (NHM)): National Health Mission (NHM) (scheme_C11) is administered by Ministry of Health and Family Welfare, Government of India. It is available in Central / All India; implemented in all States including Tamil Nadu. Official website: https://nhm.gov.in/. Application portal: https://nhm.gov.in/. Summary: Umbrella public-health mission supporting rural and urban health services, maternal and child health, communicable and non-communicable disease programmes, health-system strengthening and free or subsidized public services.
3. [chk_3_scheme] (National Health Mission (NHM)): Eligibility criteria for National Health Mission (NHM): Income limit: Varies by programme; many public-health services are not income-restricted. BPL/SECC required: Varies by programme. Age group: All Ages. Target beneficiaries: Residents using public health services and programme-specific target groups.
4. [chk_4_scheme] (National Health Mission (NHM)): Key facts about National Health Mission (NHM): Department: Ministry of Health and Family Welfare, Government of India. State: Central / All India; implemented in all States including Tamil Nadu. Coverage: Programme-specific; no single insurance amount. Cashless: Yes. Age group: All Ages. Income ceiling: Varies by programme; many public-health services are not income-restricted.
5. [chk_5_scheme] (National Health Mission (NHM)): Coverage under National Health Mission (NHM): Programme-specific; no single insurance amount. Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://nhm.gov.in/
- Application Portal: https://nhm.gov.in/
- Guidelines URL: https://nhm.gov.in/
- Application Mode: Public Health Facility Walk-in / Programme Registration
- Where to Apply: Nearest Sub-Centre, Health & Wellness Centre (HWC), Primary Health Centre (PHC), or District Hospital
- Required Documents: Identity proof where required, Programme-specific health or beneficiary record
- Helpline: 104 / 1075
- Application Steps:
  1. Visit your nearest Government Health & Wellness Centre, PHC, or Urban Primary Health Centre.
  2. Carry basic identity proof and any existing health records for programme registration (maternal, child immunization, TB, NCD, etc.).
  3. Receive free or subsidized public primary care, essential medicines, diagnostics, and referrals under the applicable NHM programme.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F20 (claim_id: `F20`, answer_id: `V078`)
**Claim:** Exclusions include treatments outside the notified emergency period.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery? (Symptoms: Knee Pain, Mild Soreness; Urgency: ROUTINE)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Nammai Kaakkum 48 (top 5):
1. [chk_1_scheme] (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
4. [chk_4_scheme] (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
5. [chk_5_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.tn.gov.in/
- Application Mode: Immediate Emergency Hospitalization (No Prior Card Required)
- Where to Apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu
- Required Documents: Identity proof where available, Accident or emergency record, Hospital admission and treatment records
- Helpline: 108 / 1800-425-3993
- Application Steps:
  1. In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital.
  2. Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval.
  3. Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F21 (claim_id: `F21`, answer_id: `V003`)
**Claim:** Benefits: The scheme provides cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, covering secondary and tertiary hospitalization, oncology, cardiac procedures, and major surgeries.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover? (Symptoms: Nausea, Sweating, Chest Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)
- Eligibility status: ELIGIBLE
- Criteria match: 100%
- Deterministic summary prefix: Congratulations! Based on your verified details, you satisfy all core eligibility criteria for **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)** (100% Criteria Match).
CRITERIA BREAKDOWN:
- Result: PASS; criterion: State Residency; requirement: Resident of Tamil Nadu; patient detail: Tamil Nadu; rule explanation: Resident of Tamil Nadu. Eligible for this Tamil Nadu scheme.
- Result: PASS; criterion: Income / Socio-Economic Category; requirement: Less than ₹120000 per family per year under existing eligibility documentation; patient detail: ₹90,000 / year; rule explanation: Official income rule: Less than ₹120000 per family per year under existing eligibility documentation.
```

human_label: 

## F22 (claim_id: `F22`, answer_id: `V074`)
**Claim:** Exclusions include routine OPD outside packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F23 (claim_id: `F23`, answer_id: `V025`)
**Claim:** CMCHIS provides coverage up to ₹25 lakh per eligible family per year for cashless treatment at empanelled or government hospitals.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Acute Urinary Retention, Abdominal Pain, Abdominal Distension; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F24 (claim_id: `F24`, answer_id: `V082`)
**Claim:** You can apply by obtaining an Income Certificate from the VAO/Tahsildar and visiting a District CMCHIS Enrollment Kiosk, e-Sevai Centre, or an empanelled hospital desk with your Tamil Nadu family/ration card, income certificate, Aadhaar, and residence proof.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover general surgery and abdominal hospitalization? (Symptoms: Nausea; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F25 (claim_id: `F25`, answer_id: `V056`)
**Claim:** Result: For the Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY), your eligibility status is NOT_ELIGIBLE with a 0% criteria match, and the final decision rests with the scheme authority.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
What coverage does AB-PMJAY provide for respiratory hospitalization and pneumonia? (Symptoms: Cough, Throat Pain, Fatigue; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (top 5):
1. [chk_1_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
3. [chk_3_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
4. [chk_4_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
5. [chk_5_scheme] (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) is a Central Government scheme available across all States and Union Territories of India. Implementation may vary by state. Check with local health authorities for state-specific enrollment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://nha.gov.in/PM-JAY
- Application Portal: https://beneficiary.nha.gov.in/
- Guidelines URL: https://pmjay.gov.in/
- Application Mode: Online Self-Verification / CSC / Empanelled Hospital Desk
- Where to Apply: AB-PMJAY Beneficiary Portal (beneficiary.nha.gov.in), Common Service Centre (CSC), or Ayushman Mitra desk at any empanelled hospital
- Required Documents: Aadhaar or approved identity proof, Ration card / family card where applicable, Ayushman beneficiary record / card
- Helpline: 14555 / 1800-11-4477
- Application Steps:
  1. Check your eligibility online at https://beneficiary.nha.gov.in/ using your mobile number, Aadhaar, or ration card / SECC details.
  2. If listed, complete Aadhaar e-KYC online or at an Ayushman Mitra / CSC kiosk to generate your Ayushman Card.
  3. Present your Ayushman Card and Aadhaar/ID proof at an empanelled public or private hospital for cashless admission.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)
- Eligibility status: NOT_ELIGIBLE
- Criteria match: 0%
- Deterministic summary prefix: You are not eligible for **Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)** because the following required criteria were not met: Income / Socio-Economic Category.
CRITERIA BREAKDOWN:
- Result: FAIL; criterion: Income / Socio-Economic Category; requirement: Primarily SECC 2011 and other notified categories; no single universal income ceiling; patient detail: ₹90,000 / year; rule explanation: Official income rule: Primarily SECC 2011 and other notified categories; no single universal income ceiling.
```

human_label: 

## F26 (claim_id: `F26`, answer_id: `V028`)
**Claim:** Official records do not explicitly list urology procedures or kidney treatment by name.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does PM-JAY or CMCHIS cover urology procedures and kidney treatment? (Symptoms: Burning Urination, Fever, Flank Pain; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F27 (claim_id: `F27`, answer_id: `V061`)
**Claim:** The scheme covers secondary and tertiary hospitalization, as well as major surgeries.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover general surgery and abdominal hospitalization? (Symptoms: Nausea, Loose Stools, Mild Belly Ache; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F28 (claim_id: `F28`, answer_id: `V077`)
**Claim:** Exclusions include routine OPD outside packages, cosmetic procedures, and non-approved treatments.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does CMCHIS or PM-JAY cover emergency stroke and neurology hospitalization? (Symptoms: Headache; Urgency: NON_URGENT)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F29 (claim_id: `F29`, answer_id: `V036`)
**Claim:** Treatment must be received at a notified Government or empanelled private hospital in Tamil Nadu.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Does Nammai Kaakkum 48 or CMCHIS cover orthopedic trauma and surgery? (Symptoms: Trauma / Injury, Inability to Bear Weight, Swelling; Urgency: ROUTINE)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Nammai Kaakkum 48 (top 5):
1. [chk_1_scheme] (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
3. [chk_3_scheme] (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
4. [chk_4_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. [chk_5_scheme] (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.tn.gov.in/
- Application Mode: Immediate Emergency Hospitalization (No Prior Card Required)
- Where to Apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu
- Required Documents: Identity proof where available, Accident or emergency record, Hospital admission and treatment records
- Helpline: 108 / 1800-425-3993
- Application Steps:
  1. In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital.
  2. Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval.
  3. Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN:
None supplied to generator (query_type=COVERAGE_QUERY).
```

human_label: 

## F30 (claim_id: `F30`, answer_id: `V001`)
**Claim:** State Residency: Required to be a resident of Tamil Nadu; your detail (Tamil Nadu) satisfies this.

**Full Generator Context (Untruncated):**
```text
USER QUESTION (patient input; not scheme evidence):
Am I eligible for AB-PMJAY or CMCHIS cashless cardiac hospitalization cover? (Symptoms: Chest Pain, Left Arm Pain / Radiation, Sweating; Urgency: EMERGENCY)

RETRIEVED OFFICIAL DOCUMENT EXCERPTS FOR Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (top 5):
1. [chk_1_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. [chk_2_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
3. [chk_3_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
4. [chk_4_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. [chk_5_scheme] (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

VERIFIED APPLICATION & WEBSITE RECORD
- Official Website: https://www.cmchistn.com/
- Application Portal: https://www.cmchistn.com/
- Guidelines URL: https://www.cmchistn.com/about.php
- Application Mode: e-Sevai / VAO Certificate + District Kiosk / Empanelled Hospital Desk
- Where to Apply: District Collectorate CMCHIS Kiosk, e-Sevai Centre, or CMCHIS Liaison Officer at empanelled hospitals (cmchistn.com)
- Required Documents: Tamil Nadu family or ration card, Income certificate, Aadhaar or identity proof, Residence proof
- Helpline: 1800-425-3993
- Application Steps:
  1. Obtain an Income Certificate from the Village Administrative Officer (VAO) / Tahsildar (via e-Sevai) confirming family income below the CMCHIS ceiling.
  2. Visit the District CMCHIS Enrollment Kiosk with your Tamil Nadu Ration/Family Card, VAO Income Certificate, and Aadhaar cards of family members.
  3. Complete biometric enrollment to get your CMCHIS Smart Card / e-card and present it at empanelled hospitals for cashless treatment.

PATIENT DETAILS
- Age: 45
- State: Tamil Nadu
- Annual income: 90000.0
- Gender: not provided
- Employment status: not provided
- Disability status: not provided
- Pregnancy status: not provided

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic rules)
- Scheme: Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)
- Eligibility status: ELIGIBLE
- Criteria match: 100%
- Deterministic summary prefix: Congratulations! Based on your verified details, you satisfy all core eligibility criteria for **Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)** (100% Criteria Match).
CRITERIA BREAKDOWN:
- Result: PASS; criterion: State Residency; requirement: Resident of Tamil Nadu; patient detail: Tamil Nadu; rule explanation: Resident of Tamil Nadu. Eligible for this Tamil Nadu scheme.
- Result: PASS; criterion: Income / Socio-Economic Category; requirement: Less than ₹120000 per family per year under existing eligibility documentation; patient detail: ₹90,000 / year; rule explanation: Official income rule: Less than ₹120000 per family per year under existing eligibility documentation.
```

human_label: 
