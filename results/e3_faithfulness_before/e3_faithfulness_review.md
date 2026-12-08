# E3 Faithfulness Blind Human Review Sheet

Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the
retrieved context chunks shown beneath it. Fill `human_label:` with `ENTAILED` or `NOT_ENTAILED`.
(Automated LLM-judge labels are intentionally omitted for blind review.)

## F01 (Source vignette: `V081`)
**Claim:** Specific package lists and exclusions can vary state-wise.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
3. `[chk_3_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Exclusions and procedures NOT covered under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Exclusions and procedures NOT covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
5. `[chk_5_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.

human_label: 

## F02 (Source vignette: `V014`)
**Claim:** Patients should verify specific inclusions and exclusions directly with the CMCHIS authority or the CMCHIS Liaison Officer at an empanelled hospital before treatment.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

human_label: 

## F03 (Source vignette: `V002`)
**Claim:** CMCHIS is administered by the Health and Family Welfare Department, Government of Tamil Nadu.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

human_label: 

## F04 (Source vignette: `V036`)
**Claim:** Surgery and trauma care and Accident injuries are listed as covered conditions and services.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
3. `[chk_3_scheme]` (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. `[chk_5_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

human_label: 

## F05 (Source vignette: `V030`)
**Claim:** The hospital emergency desk registers the trauma or accident case immediately without demanding upfront payment or pre-approval.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
4. `[chk_4_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. `[chk_5_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

human_label: 

## F06 (Source vignette: `V028`)
**Claim:** Coverage is up to ₹25 lakh per eligible family per year.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F07 (Source vignette: `V017`)
**Claim:** The ₹25 lakh coverage limit was announced in August 2026 with implementation ongoing.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

human_label: 

## F08 (Source vignette: `V013`)
**Claim:** Non-approved treatments are excluded from the scheme.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

human_label: 

## F09 (Source vignette: `V088`)
**Claim:** The provided official excerpts do not specifically name urology procedures or kidney treatment.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F10 (Source vignette: `V073`)
**Claim:** Routine OPD outside packages, cosmetic procedures, and non-approved treatments are excluded.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F11 (Source vignette: `V009`)
**Claim:** Cashless hospitalization is available for eligible Tamil Nadu resident families at empanelled or government hospitals.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F12 (Source vignette: `V077`)
**Claim:** Patients should verify specific exclusions with the scheme authority before treatment.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F13 (Source vignette: `V056`)
**Claim:** Treatment must be at an empanelled or government hospital for cashless benefit.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
3. `[chk_3_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
5. `[chk_5_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) is a Central Government scheme available across all States and Union Territories of India. Implementation may vary by state. Check with local health authorities for state-specific enrollment.

human_label: 

## F14 (Source vignette: `V003`)
**Claim:** The official website and portal for CMCHIS is https://www.cmchistn.com/.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

human_label: 

## F15 (Source vignette: `V003`)
**Claim:** Coverage is up to ₹25 lakh per eligible family per year.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

human_label: 

## F16 (Source vignette: `V009`)
**Claim:** The records do not contain information regarding PM-JAY.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F17 (Source vignette: `V028`)
**Claim:** The scheme discussed is the Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS).

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F18 (Source vignette: `V029`)
**Claim:** Routine OPD outside packages, cosmetic procedures, and non-approved treatments are excluded from CMCHIS.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F19 (Source vignette: `V069`)
**Claim:** NHM is implemented in all states, including Tamil Nadu.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (National Health Mission (NHM)): Conditions and services covered under National Health Mission (NHM): Maternal and child health; Immunization; Communicable diseases; Non-communicable diseases; Public primary healthcare. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (National Health Mission (NHM)): National Health Mission (NHM) (scheme_C11) is administered by Ministry of Health and Family Welfare, Government of India. It is available in Central / All India; implemented in all States including Tamil Nadu. Official website: https://nhm.gov.in/. Application portal: https://nhm.gov.in/. Summary: Umbrella public-health mission supporting rural and urban health services, maternal and child health, communicable and non-communicable disease programmes, health-system strengthening and free or subsidized public services.
3. `[chk_3_scheme]` (National Health Mission (NHM)): Eligibility criteria for National Health Mission (NHM): Income limit: Varies by programme; many public-health services are not income-restricted. BPL/SECC required: Varies by programme. Age group: All Ages. Target beneficiaries: Residents using public health services and programme-specific target groups.
4. `[chk_4_scheme]` (National Health Mission (NHM)): Key facts about National Health Mission (NHM): Department: Ministry of Health and Family Welfare, Government of India. State: Central / All India; implemented in all States including Tamil Nadu. Coverage: Programme-specific; no single insurance amount. Cashless: Yes. Age group: All Ages. Income ceiling: Varies by programme; many public-health services are not income-restricted.
5. `[chk_5_scheme]` (National Health Mission (NHM)): Coverage under National Health Mission (NHM): Programme-specific; no single insurance amount. Cashless treatment is available at empanelled hospitals.

human_label: 

## F20 (Source vignette: `V078`)
**Claim:** Exclusions include treatments outside the notified emergency period.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
4. `[chk_4_scheme]` (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
5. `[chk_5_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

human_label: 

## F21 (Source vignette: `V003`)
**Claim:** The scheme provides cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Key facts about Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Department: Health and Family Welfare Department, Government of Tamil Nadu. State: Tamil Nadu. Coverage: Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless: Yes. Age group: All Ages. Income ceiling: Less than ₹120000 per family per year under existing eligibility documentation.

human_label: 

## F22 (Source vignette: `V074`)
**Claim:** Routine OPD outside packages, cosmetic procedures, and non-approved treatments are excluded.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F23 (Source vignette: `V025`)
**Claim:** The coverage limit is up to ₹25 lakh per eligible family per year for cashless treatment at empanelled or government hospitals.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F24 (Source vignette: `V082`)
**Claim:** The answer mentions specific application requirements involving an annual income of ₹90,000, a VAO/Tahsildar Income Certificate, District CMCHIS Enrollment Kiosks, e-Sevai Centres, family/ration cards, Aadhaar, and residence proof.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F25 (Source vignette: `V056`)
**Claim:** AB-PMJAY provides up to ₹5 lakh per eligible family per year for listed packages with state-wise implementation variations.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Conditions and services covered under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Secondary and tertiary hospitalization; Major surgeries; Oncology; Cardiovascular procedures. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
3. `[chk_3_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Coverage under Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY): Up to ₹5 lakh per eligible family per year for listed packages (state-wise implementation may vary). Cashless treatment is available at empanelled hospitals.
4. `[chk_4_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) (scheme_C01) is administered by National Health Authority, Ministry of Health and Family Welfare, Government of India. It is available in Central / All India (implemented in most States/UTs). Official website: https://pmjay.gov.in/. Summary: Cashless secondary and tertiary hospitalization cover for eligible poor and vulnerable families at empanelled public and private hospitals across India.
5. `[chk_5_scheme]` (Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY)): Ayushman Bharat – Pradhan Mantri Jan Arogya Yojana (AB-PMJAY) is a Central Government scheme available across all States and Union Territories of India. Implementation may vary by state. Check with local health authorities for state-specific enrollment.

human_label: 

## F26 (Source vignette: `V028`)
**Claim:** The official records do not explicitly list urology procedures or kidney treatment by name.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.

human_label: 

## F27 (Source vignette: `V061`)
**Claim:** The scheme covers secondary and tertiary hospitalization, as well as major surgeries.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F28 (Source vignette: `V077`)
**Claim:** Routine OPD outside packages, cosmetic procedures, and non-approved treatments are excluded.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.

human_label: 

## F29 (Source vignette: `V036`)
**Claim:** Treatment must be received at a notified Government or empanelled private hospital in Tamil Nadu.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Nammai Kaakkum 48): Conditions and services covered under Nammai Kaakkum 48: Emergency stabilization; Accident injuries; Critical care; Surgery and trauma care. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Nammai Kaakkum 48): How to apply for Nammai Kaakkum 48: Where to apply: Emergency / Casualty Desk of any notified Government or Empanelled Private Hospital in Tamil Nadu. Official website: https://www.cmchistn.com/; Application portal: https://www.cmchistn.com/; Guidelines: https://www.tn.gov.in/. Step 1: In a road-traffic accident or eligible medical emergency in Tamil Nadu, call 108 or go immediately to the nearest notified Government or empanelled hospital. Step 2: Hospital emergency desk registers the trauma/accident case immediately without demanding upfront payment or pre-approval. Step 3: Hospital coordinates with the CMCHIS/NK48 portal for cashless stabilization and treatment during the first 48 hours. Helpline: 108 / 1800-425-3993.
3. `[chk_3_scheme]` (Nammai Kaakkum 48): Exclusions and procedures NOT covered under Nammai Kaakkum 48: Non-eligible cases; Treatment outside notified emergency period; Non-approved services. Patients should verify specific exclusions with the scheme authority before treatment.
4. `[chk_4_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 provides cashless emergency treatment during the first 48 hours.
5. `[chk_5_scheme]` (Nammai Kaakkum 48): Nammai Kaakkum 48 (scheme_TN05) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Tamil Nadu emergency-care programme providing cashless treatment during the first 48 hours after eligible road-traffic accidents and other notified emergencies, subject to current Government rules and hospital authorization.

human_label: 

## F30 (Source vignette: `V001`)
**Claim:** CMCHIS is available for eligible residents of Tamil Nadu.

**Retrieved Context Chunks:**
1. `[chk_1_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Conditions and services covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Secondary and tertiary hospitalization; Oncology; Cardiac procedures; Major surgeries. Treatment must be at an empanelled or government hospital for cashless benefit.
2. `[chk_2_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Coverage under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Up to ₹25 lakh per eligible family per year (announced August 2026; implementation ongoing). Cashless treatment is available at empanelled hospitals.
3. `[chk_3_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) (scheme_TN01) is administered by Health and Family Welfare Department, Government of Tamil Nadu. It is available in Tamil Nadu. Official website: https://www.cmchistn.com/. Application portal: https://www.cmchistn.com/. Summary: Cashless hospitalization insurance for eligible Tamil Nadu resident families at empanelled hospitals, with coverage enhanced to ₹25 lakh per family per year as announced in August 2026.
4. `[chk_4_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS) is a Tamil Nadu state-specific scheme. Only eligible residents of Tamil Nadu under current state guidelines can apply. Non-Tamil Nadu residents should check PM-JAY or their own state's equivalent health scheme.
5. `[chk_5_scheme]` (Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS)): Exclusions and procedures NOT covered under Chief Minister's Comprehensive Health Insurance Scheme (CMCHIS): Routine OPD outside packages; Cosmetic procedures; Non-approved treatment. Patients should verify specific exclusions with the scheme authority before treatment.

human_label: 
