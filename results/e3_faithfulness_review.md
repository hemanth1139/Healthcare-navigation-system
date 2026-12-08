# E3 Clinical Guideline RAG Faithfulness Blind Human Review Sheet

Instructions: For each of the 30 atomic claims below, judge strictly whether the claim is entailed by the
full generator context shown beneath it (clinical query used, non-PII patient context, deterministic rule
findings, and full untruncated parent guideline blocks). Fill `human_label:` with one of:
`ENTAILED`, `NOT_ENTAILED`, or `UNVERIFIABLE_ABSENCE`.
(Automated judge verdicts and added-detail tags are strictly omitted for blind review.)

## F01 (claim_id: `F01`, answer_id: `V079`)
**Claim:** Prompt medical reassessment is necessary if symptoms fail to improve within 48 hours of initiating treatment or if red-flag symptoms emerge [3].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Burning When Peeing; duration yesterday; suspected Clinical Evaluation for Burning When Peeing; ROUTINE triage; without Fever, Acute Urinary Retention, Flank Pain; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Burning When Peeing
- Canonical Symptoms: burning_when_peeing
- Predicted Assessment: Clinical Evaluation for Burning When Peeing
- Final Urgency Tier: ROUTINE
- Triggered Indicators: Burning When Peeing
- Negative Findings: Fever, Acute Urinary Retention, Flank Pain, Nausea, Blood in Urine, Back Pain
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "yesterday", "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c1, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.

[3] Uncomplicated Cystitis / Lower UTI (IDSA) — Symptom Relief, Prevention & Patient Return Guidance (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_04__c3, parent_id=guide_07_sec_04]
Increased oral water intake, frequent voiding, and short-term urinary analgesics such as phenazopyridine (maximum 2 days alongside antibiotics) effectively relieve acute burning discomfort. Patients taking phenazopyridine should be warned that it turns urine harmlessly bright orange-red and masks pain without treating bacterial infection. Evidence-based preventive counseling includes post-coital voiding, maintaining adequate daily hydration, wiping front to back, and avoiding spermicidal barrier contraceptives if recurrent. In postmenopausal women suffering recurrent uncomplicated cystitis, local vaginal estrogen cream restores protective lactobacilli and substantially reduces future UTI recurrences. Patients are advised to seek prompt medical reassessment if burning urination fails to improve within 48 hours of antibiotics or if fever or flank pain emerges.

[2] Acute Pyelonephritis & Urosepsis (IDSA) — Upper UTI Red Flags & Urosepsis Recognition (IDSA / ESCMID Guidelines on Acute Pyelonephritis & Urosepsis, 2025) [chunk_id=guide_06_sec_01__c1, parent_id=guide_06_sec_01]
Acute pyelonephritis is an ascending bacterial infection of the renal pelvis and parenchyma presenting with fever (>38 C), shaking chills, and unilateral or bilateral flank tenderness. Lower urinary tract symptoms such as burning urination, urinary frequency, urgency, or hematuria frequently accompany flank pain, anorexia, nausea, and persistent vomiting. Tachycardia, hypotension, tachypnea, altered mental status, rigors, or elevated serum lactate in suspected kidney infection signals urosepsis requiring immediate EMERGENCY resuscitation. Older adults and patients with diabetes mellitus may lack prominent flank pain, presenting instead with sudden confusion, generalized weakness, hypotension, or unexplained sepsis. Pregnancy-associated acute pyelonephritis carries significant risk of preterm labor, maternal sepsis, and respiratory distress and mandates immediate inpatient admission for IV antibiotics. Immediate emergency evaluation is required whenever dysuria or visible hematuria co-occurs with high fever, rigors, flank pain, or repeated vomiting preventing oral hydration.
```

human_label: 

## F02 (claim_id: `F02`, answer_id: `V016`)
**Claim:** Triage discharge is considered unsafe without diagnostic exclusion when fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status [2].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, fever, vomiting, stiff neck; duration since this morning; suspected Bacterial Meningitis (Suspected); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, fever, vomiting, stiff_neck
- Predicted Assessment: Bacterial Meningitis (Suspected)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Fever, Stiff Neck, Headache, Vomiting
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "since this morning", "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Meningeal Red Flags & Immediate Emergency Recognition (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_01__c0, parent_id=guide_04_sec_01]
Acute bacterial meningitis is a rapidly progressive central nervous system emergency classically heralded by fever, nuchal rigidity (stiff neck), severe headache, and altered mental status. Because fewer than half of adults display the full classic triad together, fever combined with any two of severe headache, stiff neck, or altered sensorium mandates immediate EMERGENCY care. A rapidly spreading petechial or non-blanching purpuric rash in a febrile patient is a critical warning of meningococcal septicemia with imminent risk of refractory shock. Photophobia, repeated vomiting, confusion, extreme lethargy, or new seizures accompanying fever indicate meningeal or parenchymal brain inflammation requiring priority emergency triage. Elderly adults aged 65 years or older, young infants, and immunocompromised hosts frequently present with isolated delirium, lethargy, or poor feeding without overt neck stiffness. Resistance to passive neck flexion (inability to touch chin to chest), Kernig sign, and Brudzinski sign indicate meningeal irritation, though normal signs never exclude meningitis.

[3] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Viral Encephalitis, Brain Abscess & Tuberculous Meningitis (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_03__c1, parent_id=guide_04_sec_03]
Fever accompanied by confusion, personality change, behavioral disturbance, seizures, or temporal lobe dysfunction suggests viral encephalitis (such as HSV-1) and requires immediate IV acyclovir. Uncomplicated viral aseptic meningitis generally presents with fever, headache, and mild neck stiffness in an alert patient with normal mentation, lymphocytic CSF, and normal CSF glucose. Focal neurological deficits, cranial nerve palsies, and subacute fever in patients with chronic sinusitis, otitis media, or dental infection raise suspicion for brain or subdural abscess. Immunocompromised or HIV-positive individuals presenting with subacute headache and fever require prompt testing for cryptococcal meningitis (CSF CrAg) and tuberculous meningitis. In Indian clinical practice, subacute fever over 1 to 3 weeks with persistent headache, vomiting, weight loss, and basal cranial nerve palsies warrants urgent evaluation for tuberculous meningitis.

[2] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.
```

human_label: 

## F03 (claim_id: `F03`, answer_id: `V003`)
**Claim:** Patients must not drive themselves [1, 2].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Nausea, sweating, chest pain; duration since this morning; suspected Acute Coronary Syndrome (Suspected Cardiac Event); EMERGENCY triage; unassessed Shortness of breath / respiratory distress; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Nausea
- Canonical Symptoms: nausea, sweating, chest_pain
- Predicted Assessment: Acute Coronary Syndrome (Suspected Cardiac Event)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Chest Pain, Sweating, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: Shortness of breath / respiratory distress
- Clinical Slots: {"onset": null, "duration": "since this morning", "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Disposition, Prehospital Navigation & Low-Risk Outpatient Care (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_04__c1, parent_id=guide_01_sec_04]
Patients presenting with ACS red flags must avoid driving themselves and immediately dial 108 or 112 for ambulance transport equipped with prehospital defibrillation and resuscitation support. Emergency triage classifies chest pain with arm or jaw radiation, sweating, dyspnea, or syncope as Priority 1 EMERGENCY requiring immediate cardiac monitoring and resuscitation bay care. Low-risk chest pain patients with a HEART score of 3 or lower, normal serial ECGs, and negative 0-hour and 2-hour hs-cTn may be discharged for outpatient cardiology follow-up within 72 hours. Reproducible focal chest-wall tenderness on palpation without autonomic features or exertional worsening supports musculoskeletal costochondritis only after ischemic causes are excluded. Clear discharge return precautions instruct patients to call emergency services immediately if chest tightness recurs, spreads to the arm or jaw, or triggers breathlessness.

[3] GERD, Dyspepsia & Cardiac-Mimic Differentiation (ACG / NICE CG184) — Cardiac-Mimic Screening vs Classic Gastroesophageal Reflux (ACG / NICE CG184 Guidelines on GERD, Dyspepsia & Chest Pain Differentiation, 2024) [chunk_id=guide_17_sec_01__c0, parent_id=guide_17_sec_01]
Because myocardial ischemia—especially inferior wall NSTEMI—frequently mimics indigestion or epigastric burning, every substernal heartburn complaint must first exclude acute coronary red flags. Cardiac red flags requiring immediate EMERGENCY care include pain provoked by exertion, crushing or squeezing chest tightness, radiation to left arm, jaw, or back, sweating, dyspnea, or dizziness. Classic GERD presents with postprandial burning heartburn rising retrosternally toward the throat and sour acid regurgitation, worsened by spicy, fatty, or late meals and lying flat. Symptom relief after liquid antacids or acid suppressants does NOT reliably exclude ACS; explicit denial of radiation, breathlessness, diaphoresis, and exertional trigger is essential. Adults aged 50 years or older, diabetic patients, smokers, and individuals with hypertension presenting with new acute upper abdominal burning require a 12-lead ECG before diagnosing simple GERD. Uncomplicated postprandial heartburn in a low-risk adult who explicitly denies arm/jaw radiation, dyspnea, cold sweat, and dizziness is triaged as NON_URGENT outpatient care.

[2] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Chest Pain Red Flags & Emergency ACS Recognition (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_01__c0, parent_id=guide_01_sec_01]
Central or substernal squeezing, crushing, heaviness, tightness, or pressure chest pain lasting more than 10 to 15 minutes or occurring at rest is a hallmark warning of acute coronary syndrome (ACS). Radiation of chest discomfort to the left arm, both shoulders, neck, lower jaw, or interscapular back strongly elevates the pretest probability of acute myocardial ischemia. Autonomic symptoms such as cold diaphoresis, unexplained dyspnea, lightheadedness, presyncope, nausea, or vomiting alongside chest discomfort constitute immediate cardiac red flags. Women, older adults aged 65 years or above, and diabetic patients may present with anginal equivalents including isolated shortness of breath, epigastric burning, or sudden profound fatigue. Pain improvement after oral antacids or sublingual nitroglycerin is not diagnostically specific and must never be used to rule out NSTE-ACS or myocardial ischemia. Any patient with suspected acute coronary syndrome requires immediate activation of emergency medical services (108 or 112) rather than self-driving or outpatient waiting.
```

human_label: 

## F04 (claim_id: `F04`, answer_id: `V035`)
**Claim:** Patients exhibiting these red‑flag symptoms must call emergency services (108 or 112) immediately.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Swelling, difficulty swallowing, stridor, shortness of breath; sudden onset; suspected Clinical Evaluation for Swelling; EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Swelling
- Canonical Symptoms: swelling, difficulty_swallowing, stridor, shortness_of_breath
- Predicted Assessment: Clinical Evaluation for Swelling
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Swelling, Difficulty Swallowing, Stridor, Shortness of Breath
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "sudden", "duration": null, "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=5):

[1] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Airway Escalation Navigation & Post-Drainage Care (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_04__c0, parent_id=guide_13_sec_04]
Any patient experiencing drooling, inspiratory stridor, inability to swallow saliva or water, facial swelling, or noisy labored breathing must call 108 or 112 immediately. Hemodynamically stable patients with severe unilateral throat pain, trismus, and fever without breathing difficulty require urgent same-day ENT specialist evaluation rather than home waiting. Attempting home gargles or waiting for oral antibiotics when swallowing liquids fails or breathing feels constricted is strictly unsafe and delays life-saving airway care. Following uncomplicated peritonsillar abscess aspiration or incision drainage, patients complete 10 days of oral amoxicillin-clavulanate or clindamycin with 24 to 48 hour ENT re-examination. Return precautions instruct patients to go straight to an emergency room if stridor develops, drooling returns, trismus worsens, or high fever recurs.

[3] GERD, Dyspepsia & Cardiac-Mimic Differentiation (ACG / NICE CG184) — Lifestyle Modification & Safe Red-Flag Escalation (ACG / NICE CG184 Guidelines on GERD, Dyspepsia & Chest Pain Differentiation, 2024) [chunk_id=guide_17_sec_04__c3, parent_id=guide_17_sec_04]
Non-pharmacologic GERD management includes elevating the head of the bed by 15 to 20 cm, avoiding lying down for 2 to 3 hours after dinner, smaller meals, and weight reduction if overweight. Limiting dietary triggers—fried foods, heavy spices, carbonated drinks, excess caffeine, chocolate, peppermint, alcohol, and tobacco smoking—reduces transient lower esophageal sphincter relaxation. Outpatient gastroenterology or GP follow-up is advised if typical heartburn persists despite 4 to 8 weeks of compliant PPI therapy or rebounds severely upon stopping. Urgent medical evaluation is indicated for progressive difficulty swallowing solids, persistent vomiting, unexplained anemia, unintentional weight loss, or dark tarry stools. Immediate 108 or 112 emergency care is mandatory if apparent heartburn becomes crushing chest pressure, radiates to the arm or jaw, or brings sweating and breathlessness.

[5] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Viral Pharyngitis, URI & Influenza-Like Illness Triage (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_01__c4, parent_id=guide_15_sec_01]
Uncomplicated acute pharyngitis and viral upper respiratory infections cause sore throat, low-grade fever, nasal congestion, rhinorrhea, mild body aches, fatigue, and mild cough. Because 70 to 85% of adult acute sore throats are viral, stable patients who swallow liquids normally and breathe comfortably are triaged as NON_URGENT or ROUTINE supportive care. Seasonal influenza-like illness (ILI) begins abruptly with fever, diffuse myalgias, headache, malaise, and dry cough, typically resolving over 5 to 7 days in healthy individuals. Coryzal symptoms—runny nose, sneezing, hoarse voice, conjunctivitis, and cough—strongly favor viral URI and argue against Group A beta-hemolytic streptococcal (GABHS) infection. Upper-airway and systemic red flags excluding routine viral URI include drooling, inability to swallow saliva, stridor, trismus, severe one-sided tonsil swelling, neck stiffness, or dyspnea. In tropical regions like India, undifferentiated acute fever with severe retro-orbital headache, myalgia, or rash without coryza warrants timely screening for dengue, malaria, or enteric fever if >48 hours.

[4] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Peritonsillar Abscess (Quinsy) & Deep Neck Space Infections (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_02__c2, parent_id=guide_13_sec_02]
Severe unilateral sore throat accompanied by fever, painful swallowing, hot-potato voice, referred ear pain, and trismus (inability to open the mouth) strongly indicates peritonsillar abscess. Oropharyngeal exam classically demonstrates asymmetric unilateral tonsillar bulge displacing the uvula toward the contralateral side alongside tender cervical lymphadenopathy. Patients with severe odynophagia and unilateral throat swelling who can still swallow saliva and breathe comfortably without stridor require URGENT same-day ENT evaluation for drainage. Deep neck space infections (retropharyngeal abscess, parapharyngeal abscess, Ludwig angina) cause neck stiffness, floor-of-mouth elevation, or chest pain with fatal risk of descending mediastinitis. Contrast-enhanced neck CT—obtained only after confirming airway stability—delineates abscess loculations, carotid sheath proximity, and mediastinal extension to guide surgical incision. Empiric IV antibiotics covering Streptococcus pyogenes, Staphylococcus aureus, and oral anaerobes (ampicillin-sulbactam, ceftriaxone plus metronidazole, or clindamycin) plus IV dexamethasone reduce edema.

[2] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Upper Airway Emergency Signs (Epiglottitis & Anaphylaxis) (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_01__c0, parent_id=guide_13_sec_01]
Acute upper airway obstruction is a life-threatening EMERGENCY signaled by inspiratory stridor, drooling, inability to swallow saliva, tripod posture, muffled voice, or gasping dyspnea. Acute epiglottitis presents with rapidly worsening severe odynophagia, high fever, toxic distress, and stridor, often with deceptively mild pharyngeal redness despite severe supraglottic swelling. When acute epiglottitis is suspected, clinicians must NEVER force the mouth open with a tongue depressor or lay the patient flat, as agitation can trigger abrupt complete airway spasm. Immediate stabilization keeps the patient upright and calm, delivers humidified oxygen, and mobilizes ENT and anesthesia teams immediately for awake fiberoptic or surgical airway readiness. Sudden throat tightness, lip or tongue swelling, hoarseness, stridor, or wheezing after food, medication, or insect sting signals anaphylaxis requiring immediate intramuscular epinephrine (0.3 to 0.5 mg). Inhalational thermal burns, caustic ingestion, or rapidly expanding neck hematoma also mandate early proactive endotracheal intubation before progressive edema obliterates the glottis.
```

human_label: 

## F05 (claim_id: `F05`, answer_id: `V030`)
**Claim:** An acutely painful, swollen, warm, and erythematous joint accompanied by fever or chills is considered septic arthritis until proven otherwise.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Swelling, inability to bear weight, joint warmth redness, fever, knee pain, knee hot, knee red, weight bearing difficulty; duration today, severity 8/10; suspected Septic Arthritis / Acute Infectious Arthropathy; EMERGENCY triage; unassessed Trauma / twisting injury mechanism; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Swelling
- Canonical Symptoms: swelling, inability_to_bear_weight, joint_warmth_redness, fever, knee_pain, knee_hot, knee_red, weight_bearing_difficulty
- Predicted Assessment: Septic Arthritis / Acute Infectious Arthropathy
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Knee Pain, Fever, Joint Warmth / Redness, Inability to Bear Weight, Swelling
- Negative Findings: None
- Unassessed / Unknown Findings: Trauma / twisting injury mechanism
- Clinical Slots: {"onset": null, "duration": "today", "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Ottawa Knee Rule & Acute Musculoskeletal Trauma Screening — Ottawa-Negative Knee Ache & Non-Traumatic Differentiation (Ottawa Knee Rule / AAOS / NICE Guidelines for Acute Knee Trauma, 2024) [chunk_id=guide_10_sec_03__c0, parent_id=guide_10_sec_03]
Gradual-onset mild knee soreness after walking or stairs without trauma, swelling, warmth, locking, or inability to bear weight is Ottawa-negative and triaged as ROUTINE outpatient care. Patellofemoral pain syndrome, mild pes anserine bursitis, and early degenerative osteoarthritis typically cause mild stiffness and anterior aching without fever or acute joint effusion. Unilateral calf swelling, deep tenderness, and warmth without knee injury require Wells scoring and venous duplex ultrasonography to exclude deep vein thrombosis (DVT). Hip joint pathology such as osteoarthritis or slipped capital femoral epiphysis can present purely as referred medial knee pain, making ipsilateral hip examination essential. Absence of fever and absence of joint warmth or erythema safely differentiate simple overuse strain from acute infectious septic arthritis.

[3] Ottawa Knee Rule & Acute Musculoskeletal Trauma Screening — Ottawa Knee Rule Triggers & Emergency Vascular Checks (Ottawa Knee Rule / AAOS / NICE Guidelines for Acute Knee Trauma, 2024) [chunk_id=guide_10_sec_01__c3, parent_id=guide_10_sec_01]
The validated Ottawa Knee Rule achieves near-100% sensitivity for clinically significant knee fractures after acute blunt or twisting trauma while reducing unnecessary X-ray exposure. Plain knee radiographs are indicated if ANY one of five Ottawa criteria applies: age 55 years or older, isolated patellar tenderness, or tenderness at the fibular head. The remaining two Ottawa Knee Rule criteria are inability to flex the knee to 90 degrees and inability to bear weight for four steps immediately after injury and during exam. Patients reporting acute knee trauma with rapid swelling, visible deformity, mechanical locking, or inability to bear weight require URGENT same-day orthopedic evaluation and X-rays. Gross tibiofemoral joint deformity, knee dislocation, absent pedal pulses, or foot paresthesia signals potential popliteal artery or peroneal nerve injury requiring immediate EMERGENCY care. Open periarticular fractures where skin laceration communicates with the joint capsule mandate emergency surgical washout, intravenous antibiotics, and tetanus immunization.

[2] Acute Septic Arthritis & Infectious Arthropathy (BSR / EULAR) — Septic Arthritis Red Flags & Immediate Emergency Triage (BSR / EULAR / EBJIS Guidelines on Acute Hot Swollen Joint & Septic Arthritis, 2023) [chunk_id=guide_09_sec_01__c0, parent_id=guide_09_sec_01]
An acutely painful, swollen, warm, and erythematous monoarticular joint accompanied by fever or chills is septic arthritis until proven otherwise and is an orthopedic EMERGENCY. Complete inability to bear weight and intense pain triggered by even minimal passive or active micromotion of the knee, hip, or shoulder strongly suggest intra-articular sepsis. Bacterial proteases and host neutrophil enzymes cause irreversible articular cartilage destruction within 24 to 48 hours and carry a 10 to 15% mortality rate if drainage is delayed. Major predisposing risk factors include prosthetic joints, rheumatoid arthritis, diabetes mellitus, chronic kidney disease, immunosuppression, recent joint injection, and skin ulceration. Absence of documented fever does not exclude septic arthritis, particularly in elderly, frail, or immunosuppressed patients or individuals taking antipyretics or corticosteroids. Any patient with acute joint pain plus fever and either joint warmth/redness or inability to bear weight must be routed immediately to an emergency department.
```

human_label: 

## F06 (claim_id: `F06`, answer_id: `V028`)
**Claim:** The combination of dysuria or visible hematuria with high fever, rigors, flank pain, or persistent vomiting requires immediate emergency evaluation.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Burning Urination, fever, flank pain, nausea, dizziness; duration today, severity 8/10; suspected Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI); EMERGENCY triage; unassessed Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Burning Urination
- Canonical Symptoms: burning_urination, fever, flank_pain, nausea, dizziness
- Predicted Assessment: Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Fever, Flank Pain, Burning Urination, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine)
- Clinical Slots: {"onset": null, "duration": "today", "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Acute Pyelonephritis & Urosepsis (IDSA) — Upper UTI Red Flags & Urosepsis Recognition (IDSA / ESCMID Guidelines on Acute Pyelonephritis & Urosepsis, 2025) [chunk_id=guide_06_sec_01__c0, parent_id=guide_06_sec_01]
Acute pyelonephritis is an ascending bacterial infection of the renal pelvis and parenchyma presenting with fever (>38 C), shaking chills, and unilateral or bilateral flank tenderness. Lower urinary tract symptoms such as burning urination, urinary frequency, urgency, or hematuria frequently accompany flank pain, anorexia, nausea, and persistent vomiting. Tachycardia, hypotension, tachypnea, altered mental status, rigors, or elevated serum lactate in suspected kidney infection signals urosepsis requiring immediate EMERGENCY resuscitation. Older adults and patients with diabetes mellitus may lack prominent flank pain, presenting instead with sudden confusion, generalized weakness, hypotension, or unexplained sepsis. Pregnancy-associated acute pyelonephritis carries significant risk of preterm labor, maternal sepsis, and respiratory distress and mandates immediate inpatient admission for IV antibiotics. Immediate emergency evaluation is required whenever dysuria or visible hematuria co-occurs with high fever, rigors, flank pain, or repeated vomiting preventing oral hydration.

[3] Renal Colic & Nephrolithiasis (EAU / AUA) — Clinical Presentation & Life-Threatening Differentials (EAU / AUA Guidelines on Urolithiasis & Acute Renal Colic, 2025) [chunk_id=guide_08_sec_01__c3, parent_id=guide_08_sec_01]
Acute renal colic from an obstructing ureteral stone causes abrupt, excruciating, undulating unilateral flank pain radiating anteriorly to the lower quadrant, groin, testis, or labia. Unlike peritonitis where patients lie motionless, renal colic typically causes constant restlessness and writhing, accompanied by nausea, vomiting, dysuria, urgency, and hematuria. Uncomplicated afebrile renal colic in a hemodynamically stable patient is triaged as URGENT for same-day parenteral analgesia and diagnostic urinary tract imaging. Concurrent fever (>=38 C), shaking chills, or hemodynamic instability converts ureteral stone colic into an immediate EMERGENCY (obstructive urosepsis) needing urgent renal decompression. In adults aged 50 years or older with hypertension or vascular disease, first-time acute flank pain with hypotension or syncope must exclude ruptured abdominal aortic aneurysm immediately. Known solitary kidney, bilateral ureteral stones causing anuria, or refractory pain and vomiting unresponsive to oral medications also mandate immediate emergency department management.

[2] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c1, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.
```

human_label: 

## F07 (claim_id: `F07`, answer_id: `V018`)
**Claim:** Patients should be advised that any sudden recurrence of severe headache, limb weakness, confusion, or visual loss requires immediate emergency intervention.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Fever, headache, nausea, left arm radiation; gradual onset, severity 8/10; suspected Migraine Episode; EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Fever
- Canonical Symptoms: fever, headache, nausea, left_arm_radiation
- Predicted Assessment: Migraine Episode
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Headache, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "gradual", "duration": null, "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=5):

[1] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Secondary Red-Flag Exclusion & Urgency Stratification (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_02__c0, parent_id=guide_16_sec_02]
Primary migraine or tension-type headache is assigned only after confirming gradual onset and verifying absence of thunderclap onset, fever, neck stiffness, papilledema, and focal weakness. New-onset headache in adults aged >=50 years mandates urgent ESR and CRP testing to exclude giant cell (temporal) arteritis—flagged by scalp tenderness, jaw claudication, or vision loss. Headache paired with unilateral painful red eye, blurred vision, rainbow halos, and firm globe requires emergency ophthalmic pressure reduction for acute angle-closure glaucoma. Severe strictly unilateral orbital piercing pain with ipsilateral tearing, nasal congestion, ptosis, and pacing agitation lasting 15 to 180 minutes identifies cluster headache rather than migraine. Headache steadily worsening over weeks, exacerbated by coughing or recumbency, or accompanied by morning vomiting warrants neuroimaging to exclude mass lesion or raised intracranial pressure. Hemodynamically stable patients matching typical migraine without red flags are triaged as NON_URGENT care, while uncomplicated mild tension headache is triaged as ROUTINE care.

[3] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c3, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.

[5] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Chest Pain Red Flags & Emergency ACS Recognition (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_01__c1, parent_id=guide_01_sec_01]
Central or substernal squeezing, crushing, heaviness, tightness, or pressure chest pain lasting more than 10 to 15 minutes or occurring at rest is a hallmark warning of acute coronary syndrome (ACS). Radiation of chest discomfort to the left arm, both shoulders, neck, lower jaw, or interscapular back strongly elevates the pretest probability of acute myocardial ischemia. Autonomic symptoms such as cold diaphoresis, unexplained dyspnea, lightheadedness, presyncope, nausea, or vomiting alongside chest discomfort constitute immediate cardiac red flags. Women, older adults aged 65 years or above, and diabetic patients may present with anginal equivalents including isolated shortness of breath, epigastric burning, or sudden profound fatigue. Pain improvement after oral antacids or sublingual nitroglycerin is not diagnostically specific and must never be used to rule out NSTE-ACS or myocardial ischemia. Any patient with suspected acute coronary syndrome requires immediate activation of emergency medical services (108 or 112) rather than self-driving or outpatient waiting.

[4] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.

[2] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Meningeal Red Flags & Immediate Emergency Recognition (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_01__c3, parent_id=guide_04_sec_01]
Acute bacterial meningitis is a rapidly progressive central nervous system emergency classically heralded by fever, nuchal rigidity (stiff neck), severe headache, and altered mental status. Because fewer than half of adults display the full classic triad together, fever combined with any two of severe headache, stiff neck, or altered sensorium mandates immediate EMERGENCY care. A rapidly spreading petechial or non-blanching purpuric rash in a febrile patient is a critical warning of meningococcal septicemia with imminent risk of refractory shock. Photophobia, repeated vomiting, confusion, extreme lethargy, or new seizures accompanying fever indicate meningeal or parenchymal brain inflammation requiring priority emergency triage. Elderly adults aged 65 years or older, young infants, and immunocompromised hosts frequently present with isolated delirium, lethargy, or poor feeding without overt neck stiffness. Resistance to passive neck flexion (inability to touch chin to chest), Kernig sign, and Brudzinski sign indicate meningeal irritation, though normal signs never exclude meningitis.
```

human_label: 

## F08 (claim_id: `F08`, answer_id: `V015`)
**Claim:** A normal neurological examination or the absence of neck stiffness does not exclude the possibility of a subarachnoid hemorrhage in the presence of a thunderclap onset.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, thunderclap headache, nausea, stiff neck; sudden onset, duration 10 minutes; suspected Acute Severe Neurological Headache (Thunderclap Pattern); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, thunderclap_headache, nausea, stiff_neck
- Predicted Assessment: Acute Severe Neurological Headache (Thunderclap Pattern)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Sudden Severe Thunderclap Headache, Stiff Neck
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "sudden", "duration": "10 minutes", "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Thunderclap Headache Definition & SAH Red Flags (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_01__c4, parent_id=guide_03_sec_01]
Under ICHD-3 criteria, a thunderclap headache is a high-intensity headache peaking instantaneously or within 1 minute of onset, classically described as the worst headache of life. Any sudden explosive headache requires immediate EMERGENCY evaluation to exclude aneurysmal subarachnoid hemorrhage (SAH), which carries substantial early mortality and rebleeding risk. Associated SAH red flags include nausea, projectile vomiting, neck stiffness (meningismus), photophobia, brief syncope, seizure activity, or focal cranial nerve palsy such as third-nerve ptosis. Sentinel warning headaches occurring days to weeks prior to major rupture represent minor aneurysm leaks and demand the exact same emergency neuroimaging workup. Headache onset during physical exertion, heavy lifting, Valsalva straining, or sexual activity elevates suspicion for aneurysmal SAH or reversible cerebral vasoconstriction syndrome. Absence of neck stiffness or a normal initial neurological examination never excludes subarachnoid hemorrhage when a patient reports an abrupt thunderclap onset.

[3] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Secondary Red-Flag Exclusion & Urgency Stratification (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_02__c0, parent_id=guide_16_sec_02]
Primary migraine or tension-type headache is assigned only after confirming gradual onset and verifying absence of thunderclap onset, fever, neck stiffness, papilledema, and focal weakness. New-onset headache in adults aged >=50 years mandates urgent ESR and CRP testing to exclude giant cell (temporal) arteritis—flagged by scalp tenderness, jaw claudication, or vision loss. Headache paired with unilateral painful red eye, blurred vision, rainbow halos, and firm globe requires emergency ophthalmic pressure reduction for acute angle-closure glaucoma. Severe strictly unilateral orbital piercing pain with ipsilateral tearing, nasal congestion, ptosis, and pacing agitation lasting 15 to 180 minutes identifies cluster headache rather than migraine. Headache steadily worsening over weeks, exacerbated by coughing or recumbency, or accompanied by morning vomiting warrants neuroimaging to exclude mass lesion or raised intracranial pressure. Hemodynamically stable patients matching typical migraine without red flags are triaged as NON_URGENT care, while uncomplicated mild tension headache is triaged as ROUTINE care.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c3, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.
```

human_label: 

## F09 (claim_id: `F09`, answer_id: `V086`)
**Claim:** Patients presenting with these symptoms require immediate emergency triage and stabilization

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, fever, stiff neck, vomiting, confusion; duration since this morning, severity 3/10; suspected Bacterial Meningitis (Suspected); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, fever, stiff_neck, vomiting, confusion
- Predicted Assessment: Bacterial Meningitis (Suspected)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Fever, Stiff Neck, Headache, Vomiting
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "since this morning", "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Meningeal Red Flags & Immediate Emergency Recognition (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_01__c0, parent_id=guide_04_sec_01]
Acute bacterial meningitis is a rapidly progressive central nervous system emergency classically heralded by fever, nuchal rigidity (stiff neck), severe headache, and altered mental status. Because fewer than half of adults display the full classic triad together, fever combined with any two of severe headache, stiff neck, or altered sensorium mandates immediate EMERGENCY care. A rapidly spreading petechial or non-blanching purpuric rash in a febrile patient is a critical warning of meningococcal septicemia with imminent risk of refractory shock. Photophobia, repeated vomiting, confusion, extreme lethargy, or new seizures accompanying fever indicate meningeal or parenchymal brain inflammation requiring priority emergency triage. Elderly adults aged 65 years or older, young infants, and immunocompromised hosts frequently present with isolated delirium, lethargy, or poor feeding without overt neck stiffness. Resistance to passive neck flexion (inability to touch chin to chest), Kernig sign, and Brudzinski sign indicate meningeal irritation, though normal signs never exclude meningitis.

[3] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Viral Encephalitis, Brain Abscess & Tuberculous Meningitis (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_03__c0, parent_id=guide_04_sec_03]
Fever accompanied by confusion, personality change, behavioral disturbance, seizures, or temporal lobe dysfunction suggests viral encephalitis (such as HSV-1) and requires immediate IV acyclovir. Uncomplicated viral aseptic meningitis generally presents with fever, headache, and mild neck stiffness in an alert patient with normal mentation, lymphocytic CSF, and normal CSF glucose. Focal neurological deficits, cranial nerve palsies, and subacute fever in patients with chronic sinusitis, otitis media, or dental infection raise suspicion for brain or subdural abscess. Immunocompromised or HIV-positive individuals presenting with subacute headache and fever require prompt testing for cryptococcal meningitis (CSF CrAg) and tuberculous meningitis. In Indian clinical practice, subacute fever over 1 to 3 weeks with persistent headache, vomiting, weight loss, and basal cranial nerve palsies warrants urgent evaluation for tuberculous meningitis.

[2] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.
```

human_label: 

## F10 (claim_id: `F10`, answer_id: `V069`)
**Claim:** Although your current report is non-urgent, any escalation of pain to ≥8/10 or the development of systemic red flags necessitates immediate emergency care.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Fatigue, body aches; duration since this morning, severity 8/10; suspected Clinical Evaluation for Fatigue; NON URGENT triage; without Stiff Neck, Fever, Shortness of Breath; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Fatigue
- Canonical Symptoms: fatigue, body_aches
- Predicted Assessment: Clinical Evaluation for Fatigue
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Fatigue, Body Aches
- Negative Findings: Stiff Neck, Fever, Shortness of Breath, Vomiting, Headache
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "since this morning", "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=5):

[1] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.

[3] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Four-Tier Clinical Urgency Navigation Matrix (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_01__c2, parent_id=guide_20_sec_01]
Structured clinical triage classifies every patient presentation into four deterministic urgency tiers: EMERGENCY (immediate 108/112), URGENT (same-day 4–6 hours), NON_URGENT (24–48 hours), and ROUTINE. Priority 1 deterministic EMERGENCY rules cannot be downgraded by reassuring self-assessments whenever ACS, BE-FAST stroke, thunderclap/meningitis, airway, septic joint, AUR, or urosepsis flags exist. URGENT tier presentations—Ottawa-positive knee trauma, suspected appendicitis, moderate CURB-65 pneumonia, peritonsillar infection, renal colic, or gross hematuria—require same-day diagnostic evaluation. NON_URGENT tier conditions (uncomplicated cystitis, acute bronchitis, viral pharyngitis, typical migraine, mild gastroenteritis, classic GERD) receive timely outpatient guidance with safety-netting. ROUTINE tier covers uncomplicated mechanical low back or shoulder strain, mild tension headache, and stable low-grade viral URI without red flags or high-risk patient profile escalations. Contradictory patient descriptions (for example reporting both mild pain and 10/10 agony, or both sudden and gradual onset) trigger explicit clarification before finalizing urgency.

[5] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Peritonsillar Abscess (Quinsy) & Deep Neck Space Infections (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_02__c2, parent_id=guide_13_sec_02]
Severe unilateral sore throat accompanied by fever, painful swallowing, hot-potato voice, referred ear pain, and trismus (inability to open the mouth) strongly indicates peritonsillar abscess. Oropharyngeal exam classically demonstrates asymmetric unilateral tonsillar bulge displacing the uvula toward the contralateral side alongside tender cervical lymphadenopathy. Patients with severe odynophagia and unilateral throat swelling who can still swallow saliva and breathe comfortably without stridor require URGENT same-day ENT evaluation for drainage. Deep neck space infections (retropharyngeal abscess, parapharyngeal abscess, Ludwig angina) cause neck stiffness, floor-of-mouth elevation, or chest pain with fatal risk of descending mediastinitis. Contrast-enhanced neck CT—obtained only after confirming airway stability—delineates abscess loculations, carotid sheath proximity, and mediastinal extension to guide surgical incision. Empiric IV antibiotics covering Streptococcus pyogenes, Staphylococcus aureus, and oral anaerobes (ampicillin-sulbactam, ceftriaxone plus metronidazole, or clindamycin) plus IV dexamethasone reduce edema.

[4] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Mandatory Safety-Netting & Follow-Up Escalation Triggers (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_03__c2, parent_id=guide_20_sec_03]
Every NON_URGENT or ROUTINE navigation summary must include explicit safety-netting instructions detailing concrete warning signs that trigger immediate escalation to emergency care. Universal systemic escalation triggers include new high fever (>38.5 C) with chills, confusion or extreme drowsiness, fainting, intractable vomiting blocking hydration, or escalating pain >=8/10. Organ-specific escalation triggers include chest pressure or arm/jaw spread, resting breathlessness, facial droop or slurred speech, stiff neck, anuria, flank pain with fever, or bleeding. Patients advised home self-care must book formal medical re-evaluation if acute symptoms show no improvement after 48 to 72 hours or worsen steadily despite supportive measures. Caregivers monitoring infants, elderly adults, or pregnant patients must act promptly on subtle behavioral changes such as poor feeding, confusion, or dizziness.

[2] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Viral Pharyngitis, URI & Influenza-Like Illness Triage (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_01__c0, parent_id=guide_15_sec_01]
Uncomplicated acute pharyngitis and viral upper respiratory infections cause sore throat, low-grade fever, nasal congestion, rhinorrhea, mild body aches, fatigue, and mild cough. Because 70 to 85% of adult acute sore throats are viral, stable patients who swallow liquids normally and breathe comfortably are triaged as NON_URGENT or ROUTINE supportive care. Seasonal influenza-like illness (ILI) begins abruptly with fever, diffuse myalgias, headache, malaise, and dry cough, typically resolving over 5 to 7 days in healthy individuals. Coryzal symptoms—runny nose, sneezing, hoarse voice, conjunctivitis, and cough—strongly favor viral URI and argue against Group A beta-hemolytic streptococcal (GABHS) infection. Upper-airway and systemic red flags excluding routine viral URI include drooling, inability to swallow saliva, stridor, trismus, severe one-sided tonsil swelling, neck stiffness, or dyspnea. In tropical regions like India, undifferentiated acute fever with severe retro-orbital headache, myalgia, or rash without coryza warrants timely screening for dengue, malaria, or enteric fever if >48 hours.
```

human_label: 

## F11 (claim_id: `F11`, answer_id: `V014`)
**Claim:** Red‑Flag Warning Signs: Meningeal/Neurological: Neck stiffness (meningismus), projectile vomiting, photophobia, seizure activity, focal cranial nerve palsy, or syncope are associated red flags for SAH.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, thunderclap headache, vomiting, dizziness; severity 9/10; suspected Acute Severe Neurological Headache (Thunderclap Pattern); EMERGENCY triage; unassessed Neck stiffness & high fever (Meningeal irritation signs); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, thunderclap_headache, vomiting, dizziness
- Predicted Assessment: Acute Severe Neurological Headache (Thunderclap Pattern)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Sudden Severe Thunderclap Headache, Vomiting, Dizziness
- Negative Findings: None
- Unassessed / Unknown Findings: Neck stiffness & high fever (Meningeal irritation signs)
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 9, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c2, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.

[3] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Secondary Vascular & Intracranial Thunderclap Etiologies (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_03__c1, parent_id=guide_03_sec_03]
Carotid or vertebral artery dissection presents with sudden unilateral head or neck pain, often after minor neck trauma or manipulation, paired with Horner syndrome or ischemic stroke deficits. Cerebral venous sinus thrombosis (CVST) causes thunderclap or progressive headache with papilledema, seizures, or focal weakness, particularly during pregnancy, postpartum, or estrogen use. Pituitary apoplexy produces abrupt retro-orbital thunderclap headache with acute visual field loss, diplopia, and hypotension from acute adrenal crisis requiring stress-dose hydrocortisone. Hypertensive encephalopathy and preeclampsia or eclampsia after 20 weeks gestation up to 6 weeks postpartum demand urgent blood pressure check and intravenous magnesium sulfate. Reversible cerebral vasoconstriction syndrome (RCVS) manifests with recurrent thunderclap headaches over days, often triggered by vasoactive decongestants, triptans, or serotonergic drugs.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Thunderclap Headache Definition & SAH Red Flags (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_01__c0, parent_id=guide_03_sec_01]
Under ICHD-3 criteria, a thunderclap headache is a high-intensity headache peaking instantaneously or within 1 minute of onset, classically described as the worst headache of life. Any sudden explosive headache requires immediate EMERGENCY evaluation to exclude aneurysmal subarachnoid hemorrhage (SAH), which carries substantial early mortality and rebleeding risk. Associated SAH red flags include nausea, projectile vomiting, neck stiffness (meningismus), photophobia, brief syncope, seizure activity, or focal cranial nerve palsy such as third-nerve ptosis. Sentinel warning headaches occurring days to weeks prior to major rupture represent minor aneurysm leaks and demand the exact same emergency neuroimaging workup. Headache onset during physical exertion, heavy lifting, Valsalva straining, or sexual activity elevates suspicion for aneurysmal SAH or reversible cerebral vasoconstriction syndrome. Absence of neck stiffness or a normal initial neurological examination never excludes subarachnoid hemorrhage when a patient reports an abrupt thunderclap onset.
```

human_label: 

## F12 (claim_id: `F12`, answer_id: `V074`)
**Claim:** Patients should be advised to seek emergency care if they experience a recurrence of sudden severe headache, visual loss, limb weakness, confusion, fever, or neck stiffness.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache; sudden onset, severity 3/10; suspected Migraine Episode; NON URGENT triage; without Fever, Nausea; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache
- Predicted Assessment: Migraine Episode
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Headache
- Negative Findings: Fever, Nausea
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "sudden", "duration": null, "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Secondary Red-Flag Exclusion & Urgency Stratification (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_02__c0, parent_id=guide_16_sec_02]
Primary migraine or tension-type headache is assigned only after confirming gradual onset and verifying absence of thunderclap onset, fever, neck stiffness, papilledema, and focal weakness. New-onset headache in adults aged >=50 years mandates urgent ESR and CRP testing to exclude giant cell (temporal) arteritis—flagged by scalp tenderness, jaw claudication, or vision loss. Headache paired with unilateral painful red eye, blurred vision, rainbow halos, and firm globe requires emergency ophthalmic pressure reduction for acute angle-closure glaucoma. Severe strictly unilateral orbital piercing pain with ipsilateral tearing, nasal congestion, ptosis, and pacing agitation lasting 15 to 180 minutes identifies cluster headache rather than migraine. Headache steadily worsening over weeks, exacerbated by coughing or recumbency, or accompanied by morning vomiting warrants neuroimaging to exclude mass lesion or raised intracranial pressure. Hemodynamically stable patients matching typical migraine without red flags are triaged as NON_URGENT care, while uncomplicated mild tension headache is triaged as ROUTINE care.

[3] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Thunderclap Headache Definition & SAH Red Flags (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_01__c0, parent_id=guide_03_sec_01]
Under ICHD-3 criteria, a thunderclap headache is a high-intensity headache peaking instantaneously or within 1 minute of onset, classically described as the worst headache of life. Any sudden explosive headache requires immediate EMERGENCY evaluation to exclude aneurysmal subarachnoid hemorrhage (SAH), which carries substantial early mortality and rebleeding risk. Associated SAH red flags include nausea, projectile vomiting, neck stiffness (meningismus), photophobia, brief syncope, seizure activity, or focal cranial nerve palsy such as third-nerve ptosis. Sentinel warning headaches occurring days to weeks prior to major rupture represent minor aneurysm leaks and demand the exact same emergency neuroimaging workup. Headache onset during physical exertion, heavy lifting, Valsalva straining, or sexual activity elevates suspicion for aneurysmal SAH or reversible cerebral vasoconstriction syndrome. Absence of neck stiffness or a normal initial neurological examination never excludes subarachnoid hemorrhage when a patient reports an abrupt thunderclap onset.

[4] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c3, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.
```

human_label: 

## F13 (claim_id: `F13`, answer_id: `V054`)
**Claim:** Red-Flag Warning Signs: Immediate emergency escalation is required if you experience labored breathing, inability to swallow saliva, a non-blanching petechial rash, stiff neck, confusion, or severe one-sided tonsil swelling

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, fatigue, throat pain; duration 2 days, severity 3/10; suspected Acute Pharyngitis / Upper Respiratory Tract Infection; NON URGENT triage; without Fever, Difficulty Swallowing; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, fatigue, throat_pain
- Predicted Assessment: Acute Pharyngitis / Upper Respiratory Tract Infection
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Throat Pain, Headache, Fatigue
- Negative Findings: Fever, Difficulty Swallowing
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "2 days", "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=5):

[1] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Viral Pharyngitis, URI & Influenza-Like Illness Triage (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_01__c0, parent_id=guide_15_sec_01]
Uncomplicated acute pharyngitis and viral upper respiratory infections cause sore throat, low-grade fever, nasal congestion, rhinorrhea, mild body aches, fatigue, and mild cough. Because 70 to 85% of adult acute sore throats are viral, stable patients who swallow liquids normally and breathe comfortably are triaged as NON_URGENT or ROUTINE supportive care. Seasonal influenza-like illness (ILI) begins abruptly with fever, diffuse myalgias, headache, malaise, and dry cough, typically resolving over 5 to 7 days in healthy individuals. Coryzal symptoms—runny nose, sneezing, hoarse voice, conjunctivitis, and cough—strongly favor viral URI and argue against Group A beta-hemolytic streptococcal (GABHS) infection. Upper-airway and systemic red flags excluding routine viral URI include drooling, inability to swallow saliva, stridor, trismus, severe one-sided tonsil swelling, neck stiffness, or dyspnea. In tropical regions like India, undifferentiated acute fever with severe retro-orbital headache, myalgia, or rash without coryza warrants timely screening for dengue, malaria, or enteric fever if >48 hours.

[3] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Self-Care Measures & Safety-Netting Return Triggers (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_04__c2, parent_id=guide_15_sec_04]
Warm saltwater gargles (half teaspoon salt in warm water), soothing warm beverages, throat lozenges, saline nasal sprays, and adequate rest relieve URI discomfort safely. Consistent oral hydration with water, clear soups, or oral rehydration solution prevents mild fever-associated dehydration without needing intravenous infusions in stable outpatients. Outpatient physician follow-up within 48 to 72 hours is recommended if sore throat worsens, fever stays above 38.5 C for >3 days, or swallowing pain limits fluid intake. Immediate emergency escalation is required if breathing becomes labored, saliva cannot be swallowed, a non-blanching petechial rash appears, or stiff neck/confusion develops. Clear patient counseling reassures that uncomplicated viral colds resolve progressively within 7 to 10 days while encouraging timely care if red flags emerge.

[5] Community-Acquired Pneumonia & CURB-65 Triage (NICE NG250) — Pneumonia Recognition & Respiratory Red Flags (NICE NG250 / BTS / ATS-IDSA Guidelines for Community-Acquired Pneumonia, 2025) [chunk_id=guide_12_sec_01__c1, parent_id=guide_12_sec_01]
Community-acquired pneumonia (CAP) presents with acute cough alongside fever, shortness of breath, tachypnea, pleuritic chest pain, rigors, fatigue, and focal inspiratory crackles. Persistent cough and fever accompanied by exertional dyspnea or pleuritic chest discomfort differentiates lower-tract pneumonia (URGENT) from uncomplicated bronchitis or viral URI. Severe respiratory distress red flags—gasping for air, inability to speak full sentences, SpO2 <90 to 92%, cyanosis, respiratory rate >=30/min, or confusion—mandate immediate EMERGENCY care. Adults aged 65 years or older with pneumonia frequently lack high fever and instead develop acute delirium, unexplained falls, tachypnea, or abrupt functional decline. Purulent or rust-colored sputum with rigors and lobar consolidation favors Streptococcus pneumoniae, whereas subacute dry cough with headache or myalgias suggests atypical pathogens. Hemoptysis, drenching night sweats, unintentional weight loss, and cough persisting beyond 2 weeks require sputum testing (CBNAAT/GeneXpert) and chest X-ray for pulmonary tuberculosis.

[4] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Four-Tier Clinical Urgency Navigation Matrix (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_01__c2, parent_id=guide_20_sec_01]
Structured clinical triage classifies every patient presentation into four deterministic urgency tiers: EMERGENCY (immediate 108/112), URGENT (same-day 4–6 hours), NON_URGENT (24–48 hours), and ROUTINE. Priority 1 deterministic EMERGENCY rules cannot be downgraded by reassuring self-assessments whenever ACS, BE-FAST stroke, thunderclap/meningitis, airway, septic joint, AUR, or urosepsis flags exist. URGENT tier presentations—Ottawa-positive knee trauma, suspected appendicitis, moderate CURB-65 pneumonia, peritonsillar infection, renal colic, or gross hematuria—require same-day diagnostic evaluation. NON_URGENT tier conditions (uncomplicated cystitis, acute bronchitis, viral pharyngitis, typical migraine, mild gastroenteritis, classic GERD) receive timely outpatient guidance with safety-netting. ROUTINE tier covers uncomplicated mechanical low back or shoulder strain, mild tension headache, and stable low-grade viral URI without red flags or high-risk patient profile escalations. Contradictory patient descriptions (for example reporting both mild pain and 10/10 agony, or both sudden and gradual onset) trigger explicit clarification before finalizing urgency.

[2] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Lemierre Syndrome, Diphtheria & Post-Tonsillectomy Hemorrhage (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_03__c0, parent_id=guide_13_sec_03]
Worsening pharyngitis followed by high spiking fevers, tender lateral neck swelling along the sternocleidomastoid, and pleuritic chest pain warns of Lemierre syndrome (jugular thrombophlebitis). Unimmunized patients with sore throat, low-grade fever, massive cervical neck swelling, and a tightly adherent gray pharyngeal pseudomembrane require urgent isolation for suspected diphtheria. Any oral or pharyngeal bleeding—even minor blood-streaked spitting—between days 1 and 14 post-tonsillectomy requires immediate emergency ENT evaluation for potential arterial hemorrhage. Severe sore throat and dysphagia in a neutropenic patient receiving chemotherapy mandates immediate white cell count assessment and broad antimicrobials for severe mucositis or esophagitis. Sudden painful swallowing, pooling saliva, or unilateral wheezing after eating meat or fish bones suggests impacted foreign body requiring urgent endoscopic retrieval.
```

human_label: 

## F14 (claim_id: `F14`, answer_id: `V006`)
**Claim:** Emergency Triage: Patients presenting with these red flags are classified as Priority 1 EMERGENCY, requiring immediate cardiac monitoring and resuscitation bay care [2].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Chest Pain, shortness of breath, nausea, vomiting; suspected Acute Coronary Syndrome (Suspected Cardiac Event); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Chest Pain
- Canonical Symptoms: chest_pain, shortness_of_breath, nausea, vomiting
- Predicted Assessment: Acute Coronary Syndrome (Suspected Cardiac Event)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Chest Pain, Shortness of Breath, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Chest Pain Red Flags & Emergency ACS Recognition (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_01__c2, parent_id=guide_01_sec_01]
Central or substernal squeezing, crushing, heaviness, tightness, or pressure chest pain lasting more than 10 to 15 minutes or occurring at rest is a hallmark warning of acute coronary syndrome (ACS). Radiation of chest discomfort to the left arm, both shoulders, neck, lower jaw, or interscapular back strongly elevates the pretest probability of acute myocardial ischemia. Autonomic symptoms such as cold diaphoresis, unexplained dyspnea, lightheadedness, presyncope, nausea, or vomiting alongside chest discomfort constitute immediate cardiac red flags. Women, older adults aged 65 years or above, and diabetic patients may present with anginal equivalents including isolated shortness of breath, epigastric burning, or sudden profound fatigue. Pain improvement after oral antacids or sublingual nitroglycerin is not diagnostically specific and must never be used to rule out NSTE-ACS or myocardial ischemia. Any patient with suspected acute coronary syndrome requires immediate activation of emergency medical services (108 or 112) rather than self-driving or outpatient waiting.

[3] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Non-Ischemic Life-Threatening Chest Pain Differentials (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_03__c3, parent_id=guide_01_sec_03]
Sudden-onset maximal ripping or tearing chest pain radiating to the back with pulse deficits or systolic blood pressure difference above 20 mmHg mandates urgent CT angiography for aortic dissection. Pleuritic chest pain paired with acute dyspnea, tachycardia, hypoxia, or unilateral leg swelling warrants risk stratification for acute pulmonary embolism using Wells criteria and D-dimer or CTPA. Abrupt unilateral pleuritic pain with absent breath sounds, tracheal deviation, or hypotension signals tension pneumothorax requiring immediate needle decompression and chest tube drainage. Sharp retrosternal pain worsened by lying supine and relieved by sitting upright and leaning forward with diffuse concave ST elevation characterizes acute pericarditis rather than ACS. Severe chest pain following forceful retching or vomiting with subcutaneous emphysema requires emergency imaging to exclude esophageal perforation (Boerhaave syndrome).

[2] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Disposition, Prehospital Navigation & Low-Risk Outpatient Care (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_04__c1, parent_id=guide_01_sec_04]
Patients presenting with ACS red flags must avoid driving themselves and immediately dial 108 or 112 for ambulance transport equipped with prehospital defibrillation and resuscitation support. Emergency triage classifies chest pain with arm or jaw radiation, sweating, dyspnea, or syncope as Priority 1 EMERGENCY requiring immediate cardiac monitoring and resuscitation bay care. Low-risk chest pain patients with a HEART score of 3 or lower, normal serial ECGs, and negative 0-hour and 2-hour hs-cTn may be discharged for outpatient cardiology follow-up within 72 hours. Reproducible focal chest-wall tenderness on palpation without autonomic features or exertional worsening supports musculoskeletal costochondritis only after ischemic causes are excluded. Clear discharge return precautions instruct patients to call emergency services immediately if chest tightness recurs, spreads to the arm or jaw, or triggers breathlessness.
```

human_label: 

## F15 (claim_id: `F15`, answer_id: `V006`)
**Claim:** Red-Flag Warning Signs: Symptoms such as central/substernal chest pressure lasting over 10–15 minutes, radiation to the jaw or arms, and autonomic symptoms (nausea, vomiting, or dyspnea) are hallmark indicators of potential acute coronary syndrome (ACS) [1].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Chest Pain, shortness of breath, nausea, vomiting; suspected Acute Coronary Syndrome (Suspected Cardiac Event); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Chest Pain
- Canonical Symptoms: chest_pain, shortness_of_breath, nausea, vomiting
- Predicted Assessment: Acute Coronary Syndrome (Suspected Cardiac Event)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Chest Pain, Shortness of Breath, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Chest Pain Red Flags & Emergency ACS Recognition (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_01__c2, parent_id=guide_01_sec_01]
Central or substernal squeezing, crushing, heaviness, tightness, or pressure chest pain lasting more than 10 to 15 minutes or occurring at rest is a hallmark warning of acute coronary syndrome (ACS). Radiation of chest discomfort to the left arm, both shoulders, neck, lower jaw, or interscapular back strongly elevates the pretest probability of acute myocardial ischemia. Autonomic symptoms such as cold diaphoresis, unexplained dyspnea, lightheadedness, presyncope, nausea, or vomiting alongside chest discomfort constitute immediate cardiac red flags. Women, older adults aged 65 years or above, and diabetic patients may present with anginal equivalents including isolated shortness of breath, epigastric burning, or sudden profound fatigue. Pain improvement after oral antacids or sublingual nitroglycerin is not diagnostically specific and must never be used to rule out NSTE-ACS or myocardial ischemia. Any patient with suspected acute coronary syndrome requires immediate activation of emergency medical services (108 or 112) rather than self-driving or outpatient waiting.

[3] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Non-Ischemic Life-Threatening Chest Pain Differentials (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_03__c3, parent_id=guide_01_sec_03]
Sudden-onset maximal ripping or tearing chest pain radiating to the back with pulse deficits or systolic blood pressure difference above 20 mmHg mandates urgent CT angiography for aortic dissection. Pleuritic chest pain paired with acute dyspnea, tachycardia, hypoxia, or unilateral leg swelling warrants risk stratification for acute pulmonary embolism using Wells criteria and D-dimer or CTPA. Abrupt unilateral pleuritic pain with absent breath sounds, tracheal deviation, or hypotension signals tension pneumothorax requiring immediate needle decompression and chest tube drainage. Sharp retrosternal pain worsened by lying supine and relieved by sitting upright and leaning forward with diffuse concave ST elevation characterizes acute pericarditis rather than ACS. Severe chest pain following forceful retching or vomiting with subcutaneous emphysema requires emergency imaging to exclude esophageal perforation (Boerhaave syndrome).

[2] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Disposition, Prehospital Navigation & Low-Risk Outpatient Care (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_04__c1, parent_id=guide_01_sec_04]
Patients presenting with ACS red flags must avoid driving themselves and immediately dial 108 or 112 for ambulance transport equipped with prehospital defibrillation and resuscitation support. Emergency triage classifies chest pain with arm or jaw radiation, sweating, dyspnea, or syncope as Priority 1 EMERGENCY requiring immediate cardiac monitoring and resuscitation bay care. Low-risk chest pain patients with a HEART score of 3 or lower, normal serial ECGs, and negative 0-hour and 2-hour hs-cTn may be discharged for outpatient cardiology follow-up within 72 hours. Reproducible focal chest-wall tenderness on palpation without autonomic features or exertional worsening supports musculoskeletal costochondritis only after ischemic causes are excluded. Clear discharge return precautions instruct patients to call emergency services immediately if chest tightness recurs, spreads to the arm or jaw, or triggers breathlessness.
```

human_label: 

## F16 (claim_id: `F16`, answer_id: `V014`)
**Claim:** Clinical Limitations: A normal initial neurological examination or the absence of neck stiffness does not exclude the possibility of subarachnoid hemorrhage in patients presenting with thunderclap headache.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, thunderclap headache, vomiting, dizziness; severity 9/10; suspected Acute Severe Neurological Headache (Thunderclap Pattern); EMERGENCY triage; unassessed Neck stiffness & high fever (Meningeal irritation signs); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, thunderclap_headache, vomiting, dizziness
- Predicted Assessment: Acute Severe Neurological Headache (Thunderclap Pattern)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Sudden Severe Thunderclap Headache, Vomiting, Dizziness
- Negative Findings: None
- Unassessed / Unknown Findings: Neck stiffness & high fever (Meningeal irritation signs)
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 9, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c2, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.

[3] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Secondary Vascular & Intracranial Thunderclap Etiologies (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_03__c1, parent_id=guide_03_sec_03]
Carotid or vertebral artery dissection presents with sudden unilateral head or neck pain, often after minor neck trauma or manipulation, paired with Horner syndrome or ischemic stroke deficits. Cerebral venous sinus thrombosis (CVST) causes thunderclap or progressive headache with papilledema, seizures, or focal weakness, particularly during pregnancy, postpartum, or estrogen use. Pituitary apoplexy produces abrupt retro-orbital thunderclap headache with acute visual field loss, diplopia, and hypotension from acute adrenal crisis requiring stress-dose hydrocortisone. Hypertensive encephalopathy and preeclampsia or eclampsia after 20 weeks gestation up to 6 weeks postpartum demand urgent blood pressure check and intravenous magnesium sulfate. Reversible cerebral vasoconstriction syndrome (RCVS) manifests with recurrent thunderclap headaches over days, often triggered by vasoactive decongestants, triptans, or serotonergic drugs.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Thunderclap Headache Definition & SAH Red Flags (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_01__c0, parent_id=guide_03_sec_01]
Under ICHD-3 criteria, a thunderclap headache is a high-intensity headache peaking instantaneously or within 1 minute of onset, classically described as the worst headache of life. Any sudden explosive headache requires immediate EMERGENCY evaluation to exclude aneurysmal subarachnoid hemorrhage (SAH), which carries substantial early mortality and rebleeding risk. Associated SAH red flags include nausea, projectile vomiting, neck stiffness (meningismus), photophobia, brief syncope, seizure activity, or focal cranial nerve palsy such as third-nerve ptosis. Sentinel warning headaches occurring days to weeks prior to major rupture represent minor aneurysm leaks and demand the exact same emergency neuroimaging workup. Headache onset during physical exertion, heavy lifting, Valsalva straining, or sexual activity elevates suspicion for aneurysmal SAH or reversible cerebral vasoconstriction syndrome. Absence of neck stiffness or a normal initial neurological examination never excludes subarachnoid hemorrhage when a patient reports an abrupt thunderclap onset.
```

human_label: 

## F17 (claim_id: `F17`, answer_id: `V026`)
**Claim:** Baseline emergency labs should include serum creatinine, electrolytes, urinalysis, and urine culture to screen for obstructive renal dysfunction and infection.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Acute Urinary Retention; severity 8/10; suspected Acute Urinary Retention (Suspected Bladder Outlet Obstruction); EMERGENCY triage; unassessed Presence of fever or rigors (Systemic urosepsis check), Flank or upper renal angle pain (Pyelonephritis / stone check); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Acute Urinary Retention
- Canonical Symptoms: acute_urinary_retention
- Predicted Assessment: Acute Urinary Retention (Suspected Bladder Outlet Obstruction)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Acute Urinary Retention
- Negative Findings: None
- Unassessed / Unknown Findings: Presence of fever or rigors (Systemic urosepsis check), Flank or upper renal angle pain (Pyelonephritis / stone check), Macroscopic hematuria (Visible blood in urine)
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Acute Urinary Retention Red Flags & Emergency Decompression (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_01__c0, parent_id=guide_05_sec_01]
Acute urinary retention (AUR) is the sudden, painful, complete inability to pass urine despite a distended, palpable suprapubic bladder and represents an immediate urological EMERGENCY. Patients reporting zero urine output for 8 to 12 hours or longer, burstingly full bladder sensation, painful suprapubic swelling, or futile straining require immediate emergency department care. Delayed bladder decompression in AUR risks severe bladder wall ischemia, detrusor muscle decompensation, ascending urosepsis, hydronephrosis, and post-renal acute kidney injury. Immediate aseptic urethral Foley catheterization (or ultrasound-guided suprapubic cystostomy if urethral passage fails) achieves rapid bladder decompression and symptom relief. Initial drained urine volume should be documented accurately, and patients must be monitored for post-obstructive diuresis (>200 mL/hour for 2 consecutive hours) to prevent hypovolemia. Painless acute urinary retention accompanied by bilateral leg weakness, saddle sensory loss, or fecal incontinence indicates acute cauda equina syndrome requiring emergency spine MRI.

[3] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Obstructive Causes, Medication Triggers & Catheter Contraindications (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_02__c1, parent_id=guide_05_sec_02]
Benign prostatic hyperplasia (BPH) is the leading etiology of spontaneous AUR in men aged 50 years and older, frequently triggered by acute prostatitis, constipation, or alcohol intake. Common offending drugs that precipitate urinary retention include anticholinergics, tricyclic antidepressants, first-generation antihistamines, nasal decongestants like pseudoephedrine, and opioids. Urethral strictures, impacted bladder stones, gross hematuria blood clots, severe phimosis, and pelvic masses (such as gravid retroverted uterus) are crucial mechanical obstructions. Suspected urethral trauma—blood at the urethral meatus, perineal hematoma, or pelvic fracture—is an absolute contraindication to blind urethral catheterization prior to retrograde urethrography. Bladder outlet obstruction from blood clots requires a large-bore (20 to 24 Fr) three-way Foley catheter for manual clot evacuation and continuous normal saline bladder irrigation. Baseline emergency labs include serum creatinine, electrolytes, urinalysis, and urine culture to screen for obstructive renal dysfunction and concomitant urinary infection.

[4] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c0, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.

[2] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Progressive LUTS & Chronic High-Pressure Obstruction (Urgent) (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_03__c0, parent_id=guide_05_sec_03]
Progressive lower urinary tract symptoms (LUTS)—weak stream, straining, urinary hesitancy, incomplete emptying, and frequent nocturia over days—without complete retention warrant URGENT urology review. Chronic high-pressure urinary retention may present insidiously with overflow dribbling incontinence, a painless distended bladder, bilateral hydroureteronephrosis, and elevated serum creatinine. Point-of-care bladder ultrasound measuring post-void residual (PVR) urine volume exceeding 150 to 300 mL identifies clinically significant incomplete emptying at high risk for AUR. An International Prostate Symptom Score (IPSS) of 20 or higher indicates severe LUTS needing prompt uroflowmetry, renal-bladder ultrasonography, and targeted prostate evaluation. Patients with worsening voiding difficulty must stop over-the-counter decongestants or sedating antihistamines and seek emergency care immediately if complete anuria occurs.
```

human_label: 

## F18 (claim_id: `F18`, answer_id: `V028`)
**Claim:** Uncomplicated cystitis strictly requires the absence of systemic or upper-tract red flags.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Burning Urination, fever, flank pain, nausea, dizziness; duration today, severity 8/10; suspected Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI); EMERGENCY triage; unassessed Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Burning Urination
- Canonical Symptoms: burning_urination, fever, flank_pain, nausea, dizziness
- Predicted Assessment: Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Fever, Flank Pain, Burning Urination, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine)
- Clinical Slots: {"onset": null, "duration": "today", "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Acute Pyelonephritis & Urosepsis (IDSA) — Upper UTI Red Flags & Urosepsis Recognition (IDSA / ESCMID Guidelines on Acute Pyelonephritis & Urosepsis, 2025) [chunk_id=guide_06_sec_01__c0, parent_id=guide_06_sec_01]
Acute pyelonephritis is an ascending bacterial infection of the renal pelvis and parenchyma presenting with fever (>38 C), shaking chills, and unilateral or bilateral flank tenderness. Lower urinary tract symptoms such as burning urination, urinary frequency, urgency, or hematuria frequently accompany flank pain, anorexia, nausea, and persistent vomiting. Tachycardia, hypotension, tachypnea, altered mental status, rigors, or elevated serum lactate in suspected kidney infection signals urosepsis requiring immediate EMERGENCY resuscitation. Older adults and patients with diabetes mellitus may lack prominent flank pain, presenting instead with sudden confusion, generalized weakness, hypotension, or unexplained sepsis. Pregnancy-associated acute pyelonephritis carries significant risk of preterm labor, maternal sepsis, and respiratory distress and mandates immediate inpatient admission for IV antibiotics. Immediate emergency evaluation is required whenever dysuria or visible hematuria co-occurs with high fever, rigors, flank pain, or repeated vomiting preventing oral hydration.

[3] Renal Colic & Nephrolithiasis (EAU / AUA) — Clinical Presentation & Life-Threatening Differentials (EAU / AUA Guidelines on Urolithiasis & Acute Renal Colic, 2025) [chunk_id=guide_08_sec_01__c3, parent_id=guide_08_sec_01]
Acute renal colic from an obstructing ureteral stone causes abrupt, excruciating, undulating unilateral flank pain radiating anteriorly to the lower quadrant, groin, testis, or labia. Unlike peritonitis where patients lie motionless, renal colic typically causes constant restlessness and writhing, accompanied by nausea, vomiting, dysuria, urgency, and hematuria. Uncomplicated afebrile renal colic in a hemodynamically stable patient is triaged as URGENT for same-day parenteral analgesia and diagnostic urinary tract imaging. Concurrent fever (>=38 C), shaking chills, or hemodynamic instability converts ureteral stone colic into an immediate EMERGENCY (obstructive urosepsis) needing urgent renal decompression. In adults aged 50 years or older with hypertension or vascular disease, first-time acute flank pain with hypotension or syncope must exclude ruptured abdominal aortic aneurysm immediately. Known solitary kidney, bilateral ureteral stones causing anuria, or refractory pain and vomiting unresponsive to oral medications also mandate immediate emergency department management.

[2] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c1, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.
```

human_label: 

## F19 (claim_id: `F19`, answer_id: `V066`)
**Claim:** Triage Classification: Mechanical, non-specific low back pain occurring without trauma, fever, or neurological deficits is classified as ROUTINE care

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Back Pain; severity 3/10; suspected Musculoskeletal Strain / Joint & Ligament Evaluation; ROUTINE triage; without Trauma / Injury, Fever, Inability to Bear Weight; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Back Pain
- Canonical Symptoms: back_pain
- Predicted Assessment: Musculoskeletal Strain / Joint & Ligament Evaluation
- Final Urgency Tier: ROUTINE
- Triggered Indicators: Back Pain
- Negative Findings: Trauma / Injury, Fever, Inability to Bear Weight, Fatigue
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Acute Gastroenteritis, Dehydration & Low Back/Shoulder Non-Red-Flag Care (NICE NG59 / NICE CKS) — Non-Traumatic Shoulder Pain Differentiation & Follow-Up (NICE NG59 / NICE CKS / WHO Guidelines on Acute Gastroenteritis & Musculoskeletal Self-Care, 2024) [chunk_id=guide_18_sec_04__c0, parent_id=guide_18_sec_04]
Mild dull shoulder discomfort after awkward sleeping posture or minor repetitive strain—without trauma, visible deformity, fever, joint redness, or chest pain—is triaged as ROUTINE care. Clinicians must always confirm that acute left shoulder or upper back pain is movement-reproducible musculoskeletal strain rather than referred cardiac angina or diaphragmatic irritation. Shoulder red flags needing urgent imaging or specialist evaluation include acute dislocation after a fall, sudden inability to abduct the arm (rotator cuff tear), or fever with hot swollen joint. Mild subacromial impingement or rotator cuff tendinopathy improves over 4 to 6 weeks with gentle pendulum range-of-motion exercises, relative load pacing, and topical or oral NSAIDs. Patients should seek GP reassessment if mild back or shoulder ache fails to improve after 2 to 4 weeks, disturbs sleep persistently, or develops arm/leg numbness or fever.

[3] Ottawa Knee Rule & Acute Musculoskeletal Trauma Screening — Ottawa-Negative Knee Ache & Non-Traumatic Differentiation (Ottawa Knee Rule / AAOS / NICE Guidelines for Acute Knee Trauma, 2024) [chunk_id=guide_10_sec_03__c0, parent_id=guide_10_sec_03]
Gradual-onset mild knee soreness after walking or stairs without trauma, swelling, warmth, locking, or inability to bear weight is Ottawa-negative and triaged as ROUTINE outpatient care. Patellofemoral pain syndrome, mild pes anserine bursitis, and early degenerative osteoarthritis typically cause mild stiffness and anterior aching without fever or acute joint effusion. Unilateral calf swelling, deep tenderness, and warmth without knee injury require Wells scoring and venous duplex ultrasonography to exclude deep vein thrombosis (DVT). Hip joint pathology such as osteoarthritis or slipped capital femoral epiphysis can present purely as referred medial knee pain, making ipsilateral hip examination essential. Absence of fever and absence of joint warmth or erythema safely differentiate simple overuse strain from acute infectious septic arthritis.

[4] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Four-Tier Clinical Urgency Navigation Matrix (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_01__c4, parent_id=guide_20_sec_01]
Structured clinical triage classifies every patient presentation into four deterministic urgency tiers: EMERGENCY (immediate 108/112), URGENT (same-day 4–6 hours), NON_URGENT (24–48 hours), and ROUTINE. Priority 1 deterministic EMERGENCY rules cannot be downgraded by reassuring self-assessments whenever ACS, BE-FAST stroke, thunderclap/meningitis, airway, septic joint, AUR, or urosepsis flags exist. URGENT tier presentations—Ottawa-positive knee trauma, suspected appendicitis, moderate CURB-65 pneumonia, peritonsillar infection, renal colic, or gross hematuria—require same-day diagnostic evaluation. NON_URGENT tier conditions (uncomplicated cystitis, acute bronchitis, viral pharyngitis, typical migraine, mild gastroenteritis, classic GERD) receive timely outpatient guidance with safety-netting. ROUTINE tier covers uncomplicated mechanical low back or shoulder strain, mild tension headache, and stable low-grade viral URI without red flags or high-risk patient profile escalations. Contradictory patient descriptions (for example reporting both mild pain and 10/10 agony, or both sudden and gradual onset) trigger explicit clarification before finalizing urgency.

[2] Acute Gastroenteritis, Dehydration & Low Back/Shoulder Non-Red-Flag Care (NICE NG59 / NICE CKS) — Non-Specific Low Back Pain: Red-Flag Screening vs Routine Care (NICE NG59 / NICE CKS / WHO Guidelines on Acute Gastroenteritis & Musculoskeletal Self-Care, 2024) [chunk_id=guide_18_sec_03__c0, parent_id=guide_18_sec_03]
Mechanical non-specific low back pain after prolonged desk sitting or mild posture strain—without leg weakness, numbness, trauma, or fever—is triaged as ROUTINE primary self-care. Mandatory cauda equina syndrome emergency red flags—saddle perineal numbness, new acute urinary retention or incontinence, fecal incontinence, and progressive leg weakness—require immediate MRI. Urgent spinal red flags include fever or chills with focal spinal percussion tenderness (spinal abscess), history of malignancy, unexplained weight loss, or major trauma/osteoporosis fracture. Under NICE NG59, routine lumbar X-rays or MRI must NOT be performed for acute non-specific low back pain (<6 weeks) lacking neurological or systemic red flags. Evidence-based self-care encourages continuing normal light daily activity rather than bed rest, applying local heat, gentle mobility stretching, and short-term oral NSAIDs if safe.
```

human_label: 

## F20 (claim_id: `F20`, answer_id: `V076`)
**Claim:** Clinical evaluation (e.g., chest X-ray or sputum testing) is indicated if a cough persists beyond 2 weeks accompanied by fever, night sweats, weight loss, or blood-stained sputum, to rule out conditions such as tuberculosis.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Cough, tickle throat; duration 2 days, severity 3/10; suspected Acute Bronchitis / Respiratory Infection; NON URGENT triage; without Chest Pain, Shortness of Breath, Fever; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Cough
- Canonical Symptoms: cough, tickle_throat
- Predicted Assessment: Acute Bronchitis / Respiratory Infection
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Cough
- Negative Findings: Chest Pain, Shortness of Breath, Fever, Blood in Urine
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "2 days", "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Acute Bronchitis & Lower Respiratory Tract Infection (NICE CG69 / Cough) — Clinical Profile & Viral Etiology of Acute Bronchitis (NICE CG69 / NICE NG120 Guidelines for Acute Cough & Bronchitis, 2023) [chunk_id=guide_14_sec_01__c4, parent_id=guide_14_sec_01]
Acute bronchitis is a self-limiting inflammation of the large bronchial airways lasting 1 to 3 weeks, caused in more than 90% of cases by viruses including rhinovirus, influenza, RSV, and adenovirus. Typical presentation features a dry hacking or productive cough following a viral cold, accompanied by clear or mucopurulent phlegm, mild fatigue, and mild substernal discomfort while coughing. Yellow or green sputum color results from airway epithelial shedding and neutrophil peroxidase activity rather than bacterial superinfection and does NOT by itself justify antibiotics. Normal resting vital signs (heart rate <100 bpm, respiratory rate <24/min, temperature <38 C, SpO2 >=95%) and clear lung fields without focal crackles clinically exclude pneumonia. Uncomplicated acute bronchitis in an otherwise healthy patient with comfortable breathing and no chest pain or high fever is triaged as NON_URGENT supportive care. Setting realistic recovery expectations is essential because acute bronchitis cough naturally lasts 2 to 3 weeks (mean 18 days) even after systemic malaise fades.

[3] Acute Bronchitis & Lower Respiratory Tract Infection (NICE CG69 / Cough) — NICE NG120 Antibiotic Stewardship & Testing Thresholds (NICE CG69 / NICE NG120 Guidelines for Acute Cough & Bronchitis, 2023) [chunk_id=guide_14_sec_02__c3, parent_id=guide_14_sec_02]
NICE NG120 and IDSA guidelines strongly advise AGAINST routine antibiotic prescribing for uncomplicated acute bronchitis because antibiotics reduce cough duration by under half a day while causing adverse effects. When clinical uncertainty exists between bronchitis and pneumonia, point-of-care CRP testing guides care: CRP <20 mg/L supports no antibiotics, 20 to 100 mg/L suggests backup prescription, and >100 mg/L indicates antibiotics. Higher-risk exceptions warranting early physician antibiotic review include systemic toxicity, preexisting COPD or bronchiectasis exacerbation, chronic heart failure, frailty, or age >=80 with comorbidities. Suspected pertussis (whooping cough) presenting with paroxysmal coughing fits, post-tussive vomiting, or inspiratory whoop warrants macrolide therapy within 21 days to curb household spread. In India, any persistent cough lasting 2 weeks or more with fever, night sweats, weight loss, or blood-stained sputum requires NTEP sputum testing (CBNAAT) and chest X-ray for tuberculosis. Inhaled beta-2 agonists like salbutamol should not be prescribed routinely for acute bronchitis unless reversible wheezing or underlying asthma/COPD bronchospasm is documented.

[2] Community-Acquired Pneumonia & CURB-65 Triage (NICE NG250) — Pneumonia Recognition & Respiratory Red Flags (NICE NG250 / BTS / ATS-IDSA Guidelines for Community-Acquired Pneumonia, 2025) [chunk_id=guide_12_sec_01__c1, parent_id=guide_12_sec_01]
Community-acquired pneumonia (CAP) presents with acute cough alongside fever, shortness of breath, tachypnea, pleuritic chest pain, rigors, fatigue, and focal inspiratory crackles. Persistent cough and fever accompanied by exertional dyspnea or pleuritic chest discomfort differentiates lower-tract pneumonia (URGENT) from uncomplicated bronchitis or viral URI. Severe respiratory distress red flags—gasping for air, inability to speak full sentences, SpO2 <90 to 92%, cyanosis, respiratory rate >=30/min, or confusion—mandate immediate EMERGENCY care. Adults aged 65 years or older with pneumonia frequently lack high fever and instead develop acute delirium, unexplained falls, tachypnea, or abrupt functional decline. Purulent or rust-colored sputum with rigors and lobar consolidation favors Streptococcus pneumoniae, whereas subacute dry cough with headache or myalgias suggests atypical pathogens. Hemoptysis, drenching night sweats, unintentional weight loss, and cough persisting beyond 2 weeks require sputum testing (CBNAAT/GeneXpert) and chest X-ray for pulmonary tuberculosis.
```

human_label: 

## F21 (claim_id: `F21`, answer_id: `V003`)
**Claim:** Triage Classification: Chest pain accompanied by sweating, dyspnea, or radiation to the arm or jaw is classified as Priority 1 EMERGENCY, necessitating immediate care in a resuscitation bay [1].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Nausea, sweating, chest pain; duration since this morning; suspected Acute Coronary Syndrome (Suspected Cardiac Event); EMERGENCY triage; unassessed Shortness of breath / respiratory distress; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Nausea
- Canonical Symptoms: nausea, sweating, chest_pain
- Predicted Assessment: Acute Coronary Syndrome (Suspected Cardiac Event)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Chest Pain, Sweating, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: Shortness of breath / respiratory distress
- Clinical Slots: {"onset": null, "duration": "since this morning", "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Disposition, Prehospital Navigation & Low-Risk Outpatient Care (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_04__c1, parent_id=guide_01_sec_04]
Patients presenting with ACS red flags must avoid driving themselves and immediately dial 108 or 112 for ambulance transport equipped with prehospital defibrillation and resuscitation support. Emergency triage classifies chest pain with arm or jaw radiation, sweating, dyspnea, or syncope as Priority 1 EMERGENCY requiring immediate cardiac monitoring and resuscitation bay care. Low-risk chest pain patients with a HEART score of 3 or lower, normal serial ECGs, and negative 0-hour and 2-hour hs-cTn may be discharged for outpatient cardiology follow-up within 72 hours. Reproducible focal chest-wall tenderness on palpation without autonomic features or exertional worsening supports musculoskeletal costochondritis only after ischemic causes are excluded. Clear discharge return precautions instruct patients to call emergency services immediately if chest tightness recurs, spreads to the arm or jaw, or triggers breathlessness.

[3] GERD, Dyspepsia & Cardiac-Mimic Differentiation (ACG / NICE CG184) — Cardiac-Mimic Screening vs Classic Gastroesophageal Reflux (ACG / NICE CG184 Guidelines on GERD, Dyspepsia & Chest Pain Differentiation, 2024) [chunk_id=guide_17_sec_01__c0, parent_id=guide_17_sec_01]
Because myocardial ischemia—especially inferior wall NSTEMI—frequently mimics indigestion or epigastric burning, every substernal heartburn complaint must first exclude acute coronary red flags. Cardiac red flags requiring immediate EMERGENCY care include pain provoked by exertion, crushing or squeezing chest tightness, radiation to left arm, jaw, or back, sweating, dyspnea, or dizziness. Classic GERD presents with postprandial burning heartburn rising retrosternally toward the throat and sour acid regurgitation, worsened by spicy, fatty, or late meals and lying flat. Symptom relief after liquid antacids or acid suppressants does NOT reliably exclude ACS; explicit denial of radiation, breathlessness, diaphoresis, and exertional trigger is essential. Adults aged 50 years or older, diabetic patients, smokers, and individuals with hypertension presenting with new acute upper abdominal burning require a 12-lead ECG before diagnosing simple GERD. Uncomplicated postprandial heartburn in a low-risk adult who explicitly denies arm/jaw radiation, dyspnea, cold sweat, and dizziness is triaged as NON_URGENT outpatient care.

[2] ACC/AHA NSTE-ACS & Chest Pain Red Flags — Chest Pain Red Flags & Emergency ACS Recognition (ACC / AHA Clinical Practice Guidelines for Chest Pain & Acute Coronary Syndromes, 2025) [chunk_id=guide_01_sec_01__c0, parent_id=guide_01_sec_01]
Central or substernal squeezing, crushing, heaviness, tightness, or pressure chest pain lasting more than 10 to 15 minutes or occurring at rest is a hallmark warning of acute coronary syndrome (ACS). Radiation of chest discomfort to the left arm, both shoulders, neck, lower jaw, or interscapular back strongly elevates the pretest probability of acute myocardial ischemia. Autonomic symptoms such as cold diaphoresis, unexplained dyspnea, lightheadedness, presyncope, nausea, or vomiting alongside chest discomfort constitute immediate cardiac red flags. Women, older adults aged 65 years or above, and diabetic patients may present with anginal equivalents including isolated shortness of breath, epigastric burning, or sudden profound fatigue. Pain improvement after oral antacids or sublingual nitroglycerin is not diagnostically specific and must never be used to rule out NSTE-ACS or myocardial ischemia. Any patient with suspected acute coronary syndrome requires immediate activation of emergency medical services (108 or 112) rather than self-driving or outpatient waiting.
```

human_label: 

## F22 (claim_id: `F22`, answer_id: `V072`)
**Claim:** Triage Criteria: Patients who are hemodynamically stable and present with a gradual-onset headache without the aforementioned red flags may be triaged as NON_URGENT

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache; gradual onset, duration 8 hours, severity 2/10; suspected Migraine Episode; NON URGENT triage; without Stiff Neck, Fever, Nausea; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache
- Predicted Assessment: Migraine Episode
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Headache
- Negative Findings: Stiff Neck, Fever, Nausea
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "gradual", "duration": "8 hours", "course": null, "severity_scale": 2, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Secondary Red-Flag Exclusion & Urgency Stratification (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_02__c0, parent_id=guide_16_sec_02]
Primary migraine or tension-type headache is assigned only after confirming gradual onset and verifying absence of thunderclap onset, fever, neck stiffness, papilledema, and focal weakness. New-onset headache in adults aged >=50 years mandates urgent ESR and CRP testing to exclude giant cell (temporal) arteritis—flagged by scalp tenderness, jaw claudication, or vision loss. Headache paired with unilateral painful red eye, blurred vision, rainbow halos, and firm globe requires emergency ophthalmic pressure reduction for acute angle-closure glaucoma. Severe strictly unilateral orbital piercing pain with ipsilateral tearing, nasal congestion, ptosis, and pacing agitation lasting 15 to 180 minutes identifies cluster headache rather than migraine. Headache steadily worsening over weeks, exacerbated by coughing or recumbency, or accompanied by morning vomiting warrants neuroimaging to exclude mass lesion or raised intracranial pressure. Hemodynamically stable patients matching typical migraine without red flags are triaged as NON_URGENT care, while uncomplicated mild tension headache is triaged as ROUTINE care.

[3] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.

[4] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Preventive Therapy, Trigger Diary & Emergency Return (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_04__c3, parent_id=guide_16_sec_04]
Preventive migraine therapy is offered when attacks occur >=4 headache days monthly, cause severe functional disability, or require acute rescue medications more than 2 days per week. First-line evidence-based migraine preventives include propranolol, amitriptyline, topiramate (contraindicated in pregnancy due to teratogenicity), candesartan, and CGRP-targeted therapies. Keeping a structured headache diary helps identify modifiable triggers such as irregular sleep, skipped meals, dehydration, caffeine withdrawal, stress letdown, and prolonged screen glare. Outpatient neurology or GP review is advised if usual headache frequency escalates, visual aura persists >60 minutes, or acute triptan/NSAID regimens fail repeatedly. Patients must seek immediate emergency care if any headache erupts explosively within seconds, accompanies fever or stiff neck, or produces weakness, numbness, confusion, or vision loss.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c3, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.
```

human_label: 

## F23 (claim_id: `F23`, answer_id: `V026`)
**Claim:** Red flags include sudden, painful, complete inability to pass urine with a distended, palpable suprapubic bladder.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Acute Urinary Retention; severity 8/10; suspected Acute Urinary Retention (Suspected Bladder Outlet Obstruction); EMERGENCY triage; unassessed Presence of fever or rigors (Systemic urosepsis check), Flank or upper renal angle pain (Pyelonephritis / stone check); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Acute Urinary Retention
- Canonical Symptoms: acute_urinary_retention
- Predicted Assessment: Acute Urinary Retention (Suspected Bladder Outlet Obstruction)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Acute Urinary Retention
- Negative Findings: None
- Unassessed / Unknown Findings: Presence of fever or rigors (Systemic urosepsis check), Flank or upper renal angle pain (Pyelonephritis / stone check), Macroscopic hematuria (Visible blood in urine)
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Acute Urinary Retention Red Flags & Emergency Decompression (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_01__c0, parent_id=guide_05_sec_01]
Acute urinary retention (AUR) is the sudden, painful, complete inability to pass urine despite a distended, palpable suprapubic bladder and represents an immediate urological EMERGENCY. Patients reporting zero urine output for 8 to 12 hours or longer, burstingly full bladder sensation, painful suprapubic swelling, or futile straining require immediate emergency department care. Delayed bladder decompression in AUR risks severe bladder wall ischemia, detrusor muscle decompensation, ascending urosepsis, hydronephrosis, and post-renal acute kidney injury. Immediate aseptic urethral Foley catheterization (or ultrasound-guided suprapubic cystostomy if urethral passage fails) achieves rapid bladder decompression and symptom relief. Initial drained urine volume should be documented accurately, and patients must be monitored for post-obstructive diuresis (>200 mL/hour for 2 consecutive hours) to prevent hypovolemia. Painless acute urinary retention accompanied by bilateral leg weakness, saddle sensory loss, or fecal incontinence indicates acute cauda equina syndrome requiring emergency spine MRI.

[3] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Obstructive Causes, Medication Triggers & Catheter Contraindications (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_02__c1, parent_id=guide_05_sec_02]
Benign prostatic hyperplasia (BPH) is the leading etiology of spontaneous AUR in men aged 50 years and older, frequently triggered by acute prostatitis, constipation, or alcohol intake. Common offending drugs that precipitate urinary retention include anticholinergics, tricyclic antidepressants, first-generation antihistamines, nasal decongestants like pseudoephedrine, and opioids. Urethral strictures, impacted bladder stones, gross hematuria blood clots, severe phimosis, and pelvic masses (such as gravid retroverted uterus) are crucial mechanical obstructions. Suspected urethral trauma—blood at the urethral meatus, perineal hematoma, or pelvic fracture—is an absolute contraindication to blind urethral catheterization prior to retrograde urethrography. Bladder outlet obstruction from blood clots requires a large-bore (20 to 24 Fr) three-way Foley catheter for manual clot evacuation and continuous normal saline bladder irrigation. Baseline emergency labs include serum creatinine, electrolytes, urinalysis, and urine culture to screen for obstructive renal dysfunction and concomitant urinary infection.

[4] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c0, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.

[2] Acute Urinary Retention & Obstructive Uropathy (AUA / EAU) — Progressive LUTS & Chronic High-Pressure Obstruction (Urgent) (AUA / EAU Guidelines on Lower Urinary Tract Obstruction & Acute Urinary Retention, 2024) [chunk_id=guide_05_sec_03__c0, parent_id=guide_05_sec_03]
Progressive lower urinary tract symptoms (LUTS)—weak stream, straining, urinary hesitancy, incomplete emptying, and frequent nocturia over days—without complete retention warrant URGENT urology review. Chronic high-pressure urinary retention may present insidiously with overflow dribbling incontinence, a painless distended bladder, bilateral hydroureteronephrosis, and elevated serum creatinine. Point-of-care bladder ultrasound measuring post-void residual (PVR) urine volume exceeding 150 to 300 mL identifies clinically significant incomplete emptying at high risk for AUR. An International Prostate Symptom Score (IPSS) of 20 or higher indicates severe LUTS needing prompt uroflowmetry, renal-bladder ultrasonography, and targeted prostate evaluation. Patients with worsening voiding difficulty must stop over-the-counter decongestants or sedating antihistamines and seek emergency care immediately if complete anuria occurs.
```

human_label: 

## F24 (claim_id: `F24`, answer_id: `V090`)
**Claim:** Patients exhibiting these BE-FAST neurological deficits must not wait for symptoms to resolve; they should call emergency services (108 or 112) immediately for transport to a stroke-ready center.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Acute Facial Droop / Weakness, facial droop weakness; sudden onset; suspected Acute Cerebrovascular Event (Suspected Stroke / TIA); EMERGENCY triage; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Acute Facial Droop / Weakness
- Canonical Symptoms: facial_droop_weakness
- Predicted Assessment: Acute Cerebrovascular Event (Suspected Stroke / TIA)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Acute Facial Droop / Weakness
- Negative Findings: None
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "sudden", "duration": null, "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] AHA/ASA BE-FAST Acute Stroke & TIA Triage — BE-FAST Recognition & Acute Stroke Red Flags (AHA / ASA Guidelines for Early Management of Patients with Acute Ischemic Stroke, 2026) [chunk_id=guide_02_sec_01__c0, parent_id=guide_02_sec_01]
The BE-FAST mnemonic screens rapidly for acute stroke using Balance loss, Eye visual field deficits, Facial drooping, Arm or leg unilateral weakness, Speech slurring, and Time critical action. Sudden onset of unilateral facial asymmetry, arm drift, hemiparesis, dysarthria, aphasia, gait ataxia, or acute monocular vision loss constitutes an immediate EMERGENCY even without headache. Establishing the exact last known well (LKW) timestamp is critical because intravenous thrombolysis and mechanical thrombectomy eligibility depend strictly on elapsed time from onset. Transient ischemic attack (TIA) deficits that resolve spontaneously still carry high 48-hour recurrent stroke risk and demand urgent same-day neuroimaging and vascular workup. Patients exhibiting acute BE-FAST neurological deficits must never wait to see if symptoms improve overnight and should call 108 or 112 immediately for transport to a stroke-ready center. Prehospital EMS notification alerts the hospital stroke team in advance, enabling direct triage to CT imaging and minimizing door-to-needle reperfusion treatment delays.

[3] Vulnerable-Population Triage Thresholds: Pediatric (<5 yr), Pregnancy, Elderly (>=65), Immunocompromised (WHO IMCI / MoHFW India STG) — Elderly (>=65 Years) Frailty & Atypical Warning Thresholds (WHO IMCI / MoHFW India Standard Treatment Guidelines (STG), 2025) [chunk_id=guide_19_sec_03__c1, parent_id=guide_19_sec_03]
Older adults aged 65 years or above presenting with chest pain, shortness of breath, dizziness, new confusion, or fever require mandatory urgency escalation due to blunted physiological responses. Acute delirium—sudden fluctuation in attention, orientation, or alertness—is often the sole initial sign of sepsis, pneumonia, UTI, myocardial infarction, stroke, or hypoxia in older adults. Silent or atypical myocardial ischemia in elderly and diabetic patients commonly manifests as unexplained weakness, sudden fatigue, nausea, dyspnea, or syncope without classic chest crushing. Dizziness or unexplained falls in adults >=65 require prompt screening for orthostatic hypotension, arrhythmias, occult hip fracture, or subdural hematoma especially if taking anticoagulants. Age-related declines in renal eGFR and polypharmacy heighten vulnerability to acute kidney injury, GI bleeding from NSAIDs, and anticholinergic delirium, demanding cautious medication review.

[2] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Mandatory Safety-Netting & Follow-Up Escalation Triggers (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_03__c2, parent_id=guide_20_sec_03]
Every NON_URGENT or ROUTINE navigation summary must include explicit safety-netting instructions detailing concrete warning signs that trigger immediate escalation to emergency care. Universal systemic escalation triggers include new high fever (>38.5 C) with chills, confusion or extreme drowsiness, fainting, intractable vomiting blocking hydration, or escalating pain >=8/10. Organ-specific escalation triggers include chest pressure or arm/jaw spread, resting breathlessness, facial droop or slurred speech, stiff neck, anuria, flank pain with fever, or bleeding. Patients advised home self-care must book formal medical re-evaluation if acute symptoms show no improvement after 48 to 72 hours or worsen steadily despite supportive measures. Caregivers monitoring infants, elderly adults, or pregnant patients must act promptly on subtle behavioral changes such as poor feeding, confusion, or dizziness.
```

human_label: 

## F25 (claim_id: `F25`, answer_id: `V080`)
**Claim:** Urgent medical evaluation is required for "alarm" symptoms, including progressive dysphagia, persistent vomiting, unexplained anemia, unintentional weight loss, or dark tarry stools [2].

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Heartburn / Acid Reflux, heartburn; severity 3/10, radiating to present; suspected Gastroesophageal Reflux Disease (GERD); NON URGENT triage; without Dizziness, Sweating, Shortness of Breath; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Heartburn / Acid Reflux
- Canonical Symptoms: heartburn
- Predicted Assessment: Gastroesophageal Reflux Disease (GERD)
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Heartburn / Acid Reflux
- Negative Findings: Dizziness, Sweating, Shortness of Breath, Nausea, Chest Pain
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": 3, "frequency": null, "radiation": "present", "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=2):

[1] GERD, Dyspepsia & Cardiac-Mimic Differentiation (ACG / NICE CG184) — Cardiac-Mimic Screening vs Classic Gastroesophageal Reflux (ACG / NICE CG184 Guidelines on GERD, Dyspepsia & Chest Pain Differentiation, 2024) [chunk_id=guide_17_sec_01__c2, parent_id=guide_17_sec_01]
Because myocardial ischemia—especially inferior wall NSTEMI—frequently mimics indigestion or epigastric burning, every substernal heartburn complaint must first exclude acute coronary red flags. Cardiac red flags requiring immediate EMERGENCY care include pain provoked by exertion, crushing or squeezing chest tightness, radiation to left arm, jaw, or back, sweating, dyspnea, or dizziness. Classic GERD presents with postprandial burning heartburn rising retrosternally toward the throat and sour acid regurgitation, worsened by spicy, fatty, or late meals and lying flat. Symptom relief after liquid antacids or acid suppressants does NOT reliably exclude ACS; explicit denial of radiation, breathlessness, diaphoresis, and exertional trigger is essential. Adults aged 50 years or older, diabetic patients, smokers, and individuals with hypertension presenting with new acute upper abdominal burning require a 12-lead ECG before diagnosing simple GERD. Uncomplicated postprandial heartburn in a low-risk adult who explicitly denies arm/jaw radiation, dyspnea, cold sweat, and dizziness is triaged as NON_URGENT outpatient care.

[2] GERD, Dyspepsia & Cardiac-Mimic Differentiation (ACG / NICE CG184) — Lifestyle Modification & Safe Red-Flag Escalation (ACG / NICE CG184 Guidelines on GERD, Dyspepsia & Chest Pain Differentiation, 2024) [chunk_id=guide_17_sec_04__c2, parent_id=guide_17_sec_04]
Non-pharmacologic GERD management includes elevating the head of the bed by 15 to 20 cm, avoiding lying down for 2 to 3 hours after dinner, smaller meals, and weight reduction if overweight. Limiting dietary triggers—fried foods, heavy spices, carbonated drinks, excess caffeine, chocolate, peppermint, alcohol, and tobacco smoking—reduces transient lower esophageal sphincter relaxation. Outpatient gastroenterology or GP follow-up is advised if typical heartburn persists despite 4 to 8 weeks of compliant PPI therapy or rebounds severely upon stopping. Urgent medical evaluation is indicated for progressive difficulty swallowing solids, persistent vomiting, unexplained anemia, unintentional weight loss, or dark tarry stools. Immediate 108 or 112 emergency care is mandatory if apparent heartburn becomes crushing chest pressure, radiates to the arm or jaw, or brings sweating and breathlessness.
```

human_label: 

## F26 (claim_id: `F26`, answer_id: `V088`)
**Claim:** Persistent localized abdominal pain paired with nausea or repeated vomiting warrants urgent surgical and imaging evaluation within 4 to 6 hours to prevent potential rupture.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Nausea, abdominal pain, back pain, vomiting; suspected Acute Appendicitis (Suspected Acute Abdomen); URGENT triage; without Abdominal Pain, Burning Urination, Fever; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Nausea
- Canonical Symptoms: nausea, abdominal_pain, back_pain, vomiting
- Predicted Assessment: Acute Appendicitis (Suspected Acute Abdomen)
- Final Urgency Tier: URGENT
- Triggered Indicators: Abdominal Pain, Nausea, Vomiting
- Negative Findings: Abdominal Pain, Burning Urination, Fever, Flank Pain
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": null, "course": null, "severity_scale": null, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Acute Appendicitis & Acute Abdomen Red Flags (WSES / Alvarado) — Acute Appendicitis Presentation & Alvarado Risk Scoring (WSES Jerusalem Guidelines / Alvarado Score for Acute Appendicitis & Acute Abdomen, 2024) [chunk_id=guide_11_sec_01__c3, parent_id=guide_11_sec_01]
Classic acute appendicitis begins as dull periumbilical visceral pain that migrates over 12 to 24 hours to the right lower quadrant (McBurney point) as parietal peritoneum inflames. Supporting features include anorexia, nausea, one or two episodes of vomiting occurring after pain onset, low-grade fever, and pain worsened by coughing, walking, or bumps. The Alvarado score assigns points for pain migration (1), anorexia (1), nausea/vomiting (1), RLQ tenderness (2), rebound tenderness (1), temperature >37.3 C (1), leukocytosis (2), and left shift (1). Persistent localized abdominal pain paired with fever, nausea, or repeated vomiting warrants URGENT general surgical and ultrasound/CT evaluation within 4 to 6 hours to prevent rupture. Alvarado scores of 7 to 10 signify high probability of acute appendicitis requiring urgent surgical assessment, while scores of 5 to 6 warrant prompt diagnostic imaging. Older adults, young children under 5 years, and pregnant patients (where the gravid uterus shifts the appendix upward) often exhibit atypical signs and higher perforation rates.

[3] Acute Appendicitis & Acute Abdomen Red Flags (WSES / Alvarado) — Life-Threatening Acute Abdomen Red Flags (Emergency) (WSES Jerusalem Guidelines / Alvarado Score for Acute Appendicitis & Acute Abdomen, 2024) [chunk_id=guide_11_sec_02__c2, parent_id=guide_11_sec_02]
Board-like abdominal wall rigidity, involuntary guarding, absent bowel sounds, and diffuse rebound tenderness indicate generalized peritonitis from viscus perforation requiring immediate EMERGENCY care. Sudden excruciating epigastric pain progressing to rigid abdomen suggests perforated peptic ulcer requiring upright radiography or CT for pneumoperitoneum and emergency surgical repair. Severe epigastric pain boring through to the mid-back with persistent vomiting and serum lipase elevated >3 times normal diagnoses acute pancreatitis needing urgent inpatient resuscitation. Bilious vomiting, complete inability to pass stool or flatus, progressive abdominal distension, and high-pitched tinkling bowel sounds indicate acute mechanical bowel obstruction. Severe abdominal pain out of proportion to minimal abdominal tenderness in an older adult with atrial fibrillation demands emergency CT angiography for acute mesenteric ischemia. All reproductive-age females presenting with acute lower abdominal pain, missed menses, vaginal bleeding, or syncope must undergo immediate pregnancy testing to rule out ruptured ectopic pregnancy.

[4] Acute Pyelonephritis & Urosepsis (IDSA) — Upper UTI Red Flags & Urosepsis Recognition (IDSA / ESCMID Guidelines on Acute Pyelonephritis & Urosepsis, 2025) [chunk_id=guide_06_sec_01__c1, parent_id=guide_06_sec_01]
Acute pyelonephritis is an ascending bacterial infection of the renal pelvis and parenchyma presenting with fever (>38 C), shaking chills, and unilateral or bilateral flank tenderness. Lower urinary tract symptoms such as burning urination, urinary frequency, urgency, or hematuria frequently accompany flank pain, anorexia, nausea, and persistent vomiting. Tachycardia, hypotension, tachypnea, altered mental status, rigors, or elevated serum lactate in suspected kidney infection signals urosepsis requiring immediate EMERGENCY resuscitation. Older adults and patients with diabetes mellitus may lack prominent flank pain, presenting instead with sudden confusion, generalized weakness, hypotension, or unexplained sepsis. Pregnancy-associated acute pyelonephritis carries significant risk of preterm labor, maternal sepsis, and respiratory distress and mandates immediate inpatient admission for IV antibiotics. Immediate emergency evaluation is required whenever dysuria or visible hematuria co-occurs with high fever, rigors, flank pain, or repeated vomiting preventing oral hydration.

[2] Acute Gastroenteritis, Dehydration & Low Back/Shoulder Non-Red-Flag Care (NICE NG59 / NICE CKS) — Acute Gastroenteritis & Dehydration Severity Triage (NICE NG59 / NICE CKS / WHO Guidelines on Acute Gastroenteritis & Musculoskeletal Self-Care, 2024) [chunk_id=guide_18_sec_01__c0, parent_id=guide_18_sec_01]
Acute uncomplicated gastroenteritis presents with sudden nausea, mild crampy abdominal discomfort, watery stools, or transient vomiting typically resolving spontaneously within 2 to 5 days. Stable patients with mild gastroenteritis who tolerate oral fluids without high fever, severe localized pain, or bloody stool are triaged as NON_URGENT supportive home care. Clinical hydration assessment grades thirst, dry mucous membranes, sunken eyes, reduced skin turgor, capillary refill time, heart rate, blood pressure, urine output, and alertness. Severe dehydration red flags—lethargy, confusion, sunken eyes, tachycardia, postural dizziness, or minimal dark urine over 12 to 24 hours—require URGENT or EMERGENCY intravenous fluids. Warning signs of invasive bacterial dysentery include high fever (>38.5 C), severe abdominal tenderness, tenesmus, or visible blood and mucus in stool needing prompt stool testing. Infants, young children, elderly adults, and pregnant patients dehydrate rapidly during persistent vomiting and require lower thresholds for same-day medical evaluation.
```

human_label: 

## F27 (claim_id: `F27`, answer_id: `V054`)
**Claim:** Triage Classification: Uncomplicated acute pharyngitis and viral upper respiratory infections (URI) in stable patients who can swallow liquids and breathe comfortably are categorized as NON_URGENT or ROUTINE

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache, fatigue, throat pain; duration 2 days, severity 3/10; suspected Acute Pharyngitis / Upper Respiratory Tract Infection; NON URGENT triage; without Fever, Difficulty Swallowing; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache, fatigue, throat_pain
- Predicted Assessment: Acute Pharyngitis / Upper Respiratory Tract Infection
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Throat Pain, Headache, Fatigue
- Negative Findings: Fever, Difficulty Swallowing
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": null, "duration": "2 days", "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=5):

[1] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Viral Pharyngitis, URI & Influenza-Like Illness Triage (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_01__c0, parent_id=guide_15_sec_01]
Uncomplicated acute pharyngitis and viral upper respiratory infections cause sore throat, low-grade fever, nasal congestion, rhinorrhea, mild body aches, fatigue, and mild cough. Because 70 to 85% of adult acute sore throats are viral, stable patients who swallow liquids normally and breathe comfortably are triaged as NON_URGENT or ROUTINE supportive care. Seasonal influenza-like illness (ILI) begins abruptly with fever, diffuse myalgias, headache, malaise, and dry cough, typically resolving over 5 to 7 days in healthy individuals. Coryzal symptoms—runny nose, sneezing, hoarse voice, conjunctivitis, and cough—strongly favor viral URI and argue against Group A beta-hemolytic streptococcal (GABHS) infection. Upper-airway and systemic red flags excluding routine viral URI include drooling, inability to swallow saliva, stridor, trismus, severe one-sided tonsil swelling, neck stiffness, or dyspnea. In tropical regions like India, undifferentiated acute fever with severe retro-orbital headache, myalgia, or rash without coryza warrants timely screening for dengue, malaria, or enteric fever if >48 hours.

[3] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Self-Care Measures & Safety-Netting Return Triggers (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_04__c2, parent_id=guide_15_sec_04]
Warm saltwater gargles (half teaspoon salt in warm water), soothing warm beverages, throat lozenges, saline nasal sprays, and adequate rest relieve URI discomfort safely. Consistent oral hydration with water, clear soups, or oral rehydration solution prevents mild fever-associated dehydration without needing intravenous infusions in stable outpatients. Outpatient physician follow-up within 48 to 72 hours is recommended if sore throat worsens, fever stays above 38.5 C for >3 days, or swallowing pain limits fluid intake. Immediate emergency escalation is required if breathing becomes labored, saliva cannot be swallowed, a non-blanching petechial rash appears, or stiff neck/confusion develops. Clear patient counseling reassures that uncomplicated viral colds resolve progressively within 7 to 10 days while encouraging timely care if red flags emerge.

[5] Community-Acquired Pneumonia & CURB-65 Triage (NICE NG250) — Pneumonia Recognition & Respiratory Red Flags (NICE NG250 / BTS / ATS-IDSA Guidelines for Community-Acquired Pneumonia, 2025) [chunk_id=guide_12_sec_01__c1, parent_id=guide_12_sec_01]
Community-acquired pneumonia (CAP) presents with acute cough alongside fever, shortness of breath, tachypnea, pleuritic chest pain, rigors, fatigue, and focal inspiratory crackles. Persistent cough and fever accompanied by exertional dyspnea or pleuritic chest discomfort differentiates lower-tract pneumonia (URGENT) from uncomplicated bronchitis or viral URI. Severe respiratory distress red flags—gasping for air, inability to speak full sentences, SpO2 <90 to 92%, cyanosis, respiratory rate >=30/min, or confusion—mandate immediate EMERGENCY care. Adults aged 65 years or older with pneumonia frequently lack high fever and instead develop acute delirium, unexplained falls, tachypnea, or abrupt functional decline. Purulent or rust-colored sputum with rigors and lobar consolidation favors Streptococcus pneumoniae, whereas subacute dry cough with headache or myalgias suggests atypical pathogens. Hemoptysis, drenching night sweats, unintentional weight loss, and cough persisting beyond 2 weeks require sputum testing (CBNAAT/GeneXpert) and chest X-ray for pulmonary tuberculosis.

[4] Red-Flag Follow-Up & Emergency Escalation Navigation Protocol (108/112 India MoHFW) — Four-Tier Clinical Urgency Navigation Matrix (MoHFW India Emergency Medical Services (108 / 112) & Referral Navigation Protocol, 2026-12) [chunk_id=guide_20_sec_01__c2, parent_id=guide_20_sec_01]
Structured clinical triage classifies every patient presentation into four deterministic urgency tiers: EMERGENCY (immediate 108/112), URGENT (same-day 4–6 hours), NON_URGENT (24–48 hours), and ROUTINE. Priority 1 deterministic EMERGENCY rules cannot be downgraded by reassuring self-assessments whenever ACS, BE-FAST stroke, thunderclap/meningitis, airway, septic joint, AUR, or urosepsis flags exist. URGENT tier presentations—Ottawa-positive knee trauma, suspected appendicitis, moderate CURB-65 pneumonia, peritonsillar infection, renal colic, or gross hematuria—require same-day diagnostic evaluation. NON_URGENT tier conditions (uncomplicated cystitis, acute bronchitis, viral pharyngitis, typical migraine, mild gastroenteritis, classic GERD) receive timely outpatient guidance with safety-netting. ROUTINE tier covers uncomplicated mechanical low back or shoulder strain, mild tension headache, and stable low-grade viral URI without red flags or high-risk patient profile escalations. Contradictory patient descriptions (for example reporting both mild pain and 10/10 agony, or both sudden and gradual onset) trigger explicit clarification before finalizing urgency.

[2] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Lemierre Syndrome, Diphtheria & Post-Tonsillectomy Hemorrhage (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_03__c0, parent_id=guide_13_sec_03]
Worsening pharyngitis followed by high spiking fevers, tender lateral neck swelling along the sternocleidomastoid, and pleuritic chest pain warns of Lemierre syndrome (jugular thrombophlebitis). Unimmunized patients with sore throat, low-grade fever, massive cervical neck swelling, and a tightly adherent gray pharyngeal pseudomembrane require urgent isolation for suspected diphtheria. Any oral or pharyngeal bleeding—even minor blood-streaked spitting—between days 1 and 14 post-tonsillectomy requires immediate emergency ENT evaluation for potential arterial hemorrhage. Severe sore throat and dysphagia in a neutropenic patient receiving chemotherapy mandates immediate white cell count assessment and broad antimicrobials for severe mucositis or esophagitis. Sudden painful swallowing, pooling saliva, or unilateral wheezing after eating meat or fish bones suggests impacted foreign body requiring urgent endoscopic retrieval.
```

human_label: 

## F28 (claim_id: `F28`, answer_id: `V028`)
**Claim:** This summary is provided as clinical reference guidance and does not constitute a diagnosis.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Burning Urination, fever, flank pain, nausea, dizziness; duration today, severity 8/10; suspected Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI); EMERGENCY triage; unassessed Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine); 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Burning Urination
- Canonical Symptoms: burning_urination, fever, flank_pain, nausea, dizziness
- Predicted Assessment: Acute Pyelonephritis / Urosepsis (Suspected Complicated Upper UTI)
- Final Urgency Tier: EMERGENCY
- Triggered Indicators: Fever, Flank Pain, Burning Urination, Nausea
- Negative Findings: None
- Unassessed / Unknown Findings: Complete urinary cessation / acute retention screening, Macroscopic hematuria (Visible blood in urine)
- Clinical Slots: {"onset": null, "duration": "today", "course": null, "severity_scale": 8, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=3):

[1] Acute Pyelonephritis & Urosepsis (IDSA) — Upper UTI Red Flags & Urosepsis Recognition (IDSA / ESCMID Guidelines on Acute Pyelonephritis & Urosepsis, 2025) [chunk_id=guide_06_sec_01__c0, parent_id=guide_06_sec_01]
Acute pyelonephritis is an ascending bacterial infection of the renal pelvis and parenchyma presenting with fever (>38 C), shaking chills, and unilateral or bilateral flank tenderness. Lower urinary tract symptoms such as burning urination, urinary frequency, urgency, or hematuria frequently accompany flank pain, anorexia, nausea, and persistent vomiting. Tachycardia, hypotension, tachypnea, altered mental status, rigors, or elevated serum lactate in suspected kidney infection signals urosepsis requiring immediate EMERGENCY resuscitation. Older adults and patients with diabetes mellitus may lack prominent flank pain, presenting instead with sudden confusion, generalized weakness, hypotension, or unexplained sepsis. Pregnancy-associated acute pyelonephritis carries significant risk of preterm labor, maternal sepsis, and respiratory distress and mandates immediate inpatient admission for IV antibiotics. Immediate emergency evaluation is required whenever dysuria or visible hematuria co-occurs with high fever, rigors, flank pain, or repeated vomiting preventing oral hydration.

[3] Renal Colic & Nephrolithiasis (EAU / AUA) — Clinical Presentation & Life-Threatening Differentials (EAU / AUA Guidelines on Urolithiasis & Acute Renal Colic, 2025) [chunk_id=guide_08_sec_01__c3, parent_id=guide_08_sec_01]
Acute renal colic from an obstructing ureteral stone causes abrupt, excruciating, undulating unilateral flank pain radiating anteriorly to the lower quadrant, groin, testis, or labia. Unlike peritonitis where patients lie motionless, renal colic typically causes constant restlessness and writhing, accompanied by nausea, vomiting, dysuria, urgency, and hematuria. Uncomplicated afebrile renal colic in a hemodynamically stable patient is triaged as URGENT for same-day parenteral analgesia and diagnostic urinary tract imaging. Concurrent fever (>=38 C), shaking chills, or hemodynamic instability converts ureteral stone colic into an immediate EMERGENCY (obstructive urosepsis) needing urgent renal decompression. In adults aged 50 years or older with hypertension or vascular disease, first-time acute flank pain with hypotension or syncope must exclude ruptured abdominal aortic aneurysm immediately. Known solitary kidney, bilateral ureteral stones causing anuria, or refractory pain and vomiting unresponsive to oral medications also mandate immediate emergency department management.

[2] Uncomplicated Cystitis / Lower UTI (IDSA) — Clinical Criteria for Uncomplicated Acute Cystitis (IDSA / NICE NG109 Guidelines for Uncomplicated Lower Urinary Tract Infection, 2024) [chunk_id=guide_07_sec_01__c1, parent_id=guide_07_sec_01]
Acute uncomplicated cystitis is a superficial bacterial infection of the bladder mucosa in non-pregnant, premenopausal, otherwise healthy women with normal urinary tract anatomy. Classic lower urinary symptoms include acute burning or stinging during urination (dysuria), increased urinary frequency, urinary urgency, and mild suprapubic pressure. Uncomplicated cystitis strictly requires the absence of upper-tract or systemic red flags: no fever (>37.8 C), no shaking chills, no flank or back pain, and no nausea or vomiting. Patients reporting isolated dysuria and urinary frequency while passing normal urine volumes without vaginal discharge have over 90% likelihood of uncomplicated cystitis. Afebrile, hemodynamically stable patients with uncomplicated lower UTI symptoms are triaged as NON_URGENT suitable for same-day or 24-hour outpatient clinic evaluation. New vaginal discharge, irritation, or pelvic pain suggests cervicitis, vulvovaginitis, or sexually transmitted infection rather than simple cystitis and warrants targeted pelvic evaluation.
```

human_label: 

## F29 (claim_id: `F29`, answer_id: `V056`)
**Claim:** The presence of coryzal symptoms (cough, nasal congestion) typically argues against Group A streptococcal infection.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Cough, throat pain, fatigue, clear mucus; duration 4 days, severity 3/10; suspected Acute Pharyngitis / Upper Respiratory Tract Infection; NON URGENT triage; without Chest Pain, Shortness of Breath, Fever; unassessed Ability to swallow fluids and manage oral secretions; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Cough
- Canonical Symptoms: cough, throat_pain, fatigue, clear_mucus
- Predicted Assessment: Acute Pharyngitis / Upper Respiratory Tract Infection
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Throat Pain, Cough, Fatigue
- Negative Findings: Chest Pain, Shortness of Breath, Fever
- Unassessed / Unknown Findings: Ability to swallow fluids and manage oral secretions
- Clinical Slots: {"onset": null, "duration": "4 days", "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Pharyngitis, Viral URI & Influenza-Like Illness Self-Care vs Red Flags (NICE NG84) — Viral Pharyngitis, URI & Influenza-Like Illness Triage (NICE NG84 / Centor Criteria / MoHFW Standard Treatment Guidelines, 2024) [chunk_id=guide_15_sec_01__c0, parent_id=guide_15_sec_01]
Uncomplicated acute pharyngitis and viral upper respiratory infections cause sore throat, low-grade fever, nasal congestion, rhinorrhea, mild body aches, fatigue, and mild cough. Because 70 to 85% of adult acute sore throats are viral, stable patients who swallow liquids normally and breathe comfortably are triaged as NON_URGENT or ROUTINE supportive care. Seasonal influenza-like illness (ILI) begins abruptly with fever, diffuse myalgias, headache, malaise, and dry cough, typically resolving over 5 to 7 days in healthy individuals. Coryzal symptoms—runny nose, sneezing, hoarse voice, conjunctivitis, and cough—strongly favor viral URI and argue against Group A beta-hemolytic streptococcal (GABHS) infection. Upper-airway and systemic red flags excluding routine viral URI include drooling, inability to swallow saliva, stridor, trismus, severe one-sided tonsil swelling, neck stiffness, or dyspnea. In tropical regions like India, undifferentiated acute fever with severe retro-orbital headache, myalgia, or rash without coryza warrants timely screening for dengue, malaria, or enteric fever if >48 hours.

[3] Community-Acquired Pneumonia & CURB-65 Triage (NICE NG250) — Pneumonia Recognition & Respiratory Red Flags (NICE NG250 / BTS / ATS-IDSA Guidelines for Community-Acquired Pneumonia, 2025) [chunk_id=guide_12_sec_01__c0, parent_id=guide_12_sec_01]
Community-acquired pneumonia (CAP) presents with acute cough alongside fever, shortness of breath, tachypnea, pleuritic chest pain, rigors, fatigue, and focal inspiratory crackles. Persistent cough and fever accompanied by exertional dyspnea or pleuritic chest discomfort differentiates lower-tract pneumonia (URGENT) from uncomplicated bronchitis or viral URI. Severe respiratory distress red flags—gasping for air, inability to speak full sentences, SpO2 <90 to 92%, cyanosis, respiratory rate >=30/min, or confusion—mandate immediate EMERGENCY care. Adults aged 65 years or older with pneumonia frequently lack high fever and instead develop acute delirium, unexplained falls, tachypnea, or abrupt functional decline. Purulent or rust-colored sputum with rigors and lobar consolidation favors Streptococcus pneumoniae, whereas subacute dry cough with headache or myalgias suggests atypical pathogens. Hemoptysis, drenching night sweats, unintentional weight loss, and cough persisting beyond 2 weeks require sputum testing (CBNAAT/GeneXpert) and chest X-ray for pulmonary tuberculosis.

[4] Acute Airway Compromise, Epiglottitis & Severe Peritonsillar Infection (ENT Red Flags) — Lemierre Syndrome, Diphtheria & Post-Tonsillectomy Hemorrhage (AAO-HNS / NICE / RCEM Clinical Guidelines for Upper Airway & Deep Neck Emergencies, 2024) [chunk_id=guide_13_sec_03__c0, parent_id=guide_13_sec_03]
Worsening pharyngitis followed by high spiking fevers, tender lateral neck swelling along the sternocleidomastoid, and pleuritic chest pain warns of Lemierre syndrome (jugular thrombophlebitis). Unimmunized patients with sore throat, low-grade fever, massive cervical neck swelling, and a tightly adherent gray pharyngeal pseudomembrane require urgent isolation for suspected diphtheria. Any oral or pharyngeal bleeding—even minor blood-streaked spitting—between days 1 and 14 post-tonsillectomy requires immediate emergency ENT evaluation for potential arterial hemorrhage. Severe sore throat and dysphagia in a neutropenic patient receiving chemotherapy mandates immediate white cell count assessment and broad antimicrobials for severe mucositis or esophagitis. Sudden painful swallowing, pooling saliva, or unilateral wheezing after eating meat or fish bones suggests impacted foreign body requiring urgent endoscopic retrieval.

[2] Acute Bronchitis & Lower Respiratory Tract Infection (NICE CG69 / Cough) — Clinical Profile & Viral Etiology of Acute Bronchitis (NICE CG69 / NICE NG120 Guidelines for Acute Cough & Bronchitis, 2023) [chunk_id=guide_14_sec_01__c0, parent_id=guide_14_sec_01]
Acute bronchitis is a self-limiting inflammation of the large bronchial airways lasting 1 to 3 weeks, caused in more than 90% of cases by viruses including rhinovirus, influenza, RSV, and adenovirus. Typical presentation features a dry hacking or productive cough following a viral cold, accompanied by clear or mucopurulent phlegm, mild fatigue, and mild substernal discomfort while coughing. Yellow or green sputum color results from airway epithelial shedding and neutrophil peroxidase activity rather than bacterial superinfection and does NOT by itself justify antibiotics. Normal resting vital signs (heart rate <100 bpm, respiratory rate <24/min, temperature <38 C, SpO2 >=95%) and clear lung fields without focal crackles clinically exclude pneumonia. Uncomplicated acute bronchitis in an otherwise healthy patient with comfortable breathing and no chest pain or high fever is triaged as NON_URGENT supportive care. Setting realistic recovery expectations is essential because acute bronchitis cough naturally lasts 2 to 3 weeks (mean 18 days) even after systemic malaise fades.
```

human_label: 

## F30 (claim_id: `F30`, answer_id: `V074`)
**Claim:** Any patient presenting with fever, stiff neck, vomiting, or altered mental status requires immediate emergency navigation.

**Full Generator Context (Untruncated):**
```text
USER QUESTION / CLINICAL QUERY USED (q_med from patient state; not guideline evidence):
Headache; sudden onset, severity 3/10; suspected Migraine Episode; NON URGENT triage; without Fever, Nausea; 45-year-old

PATIENT DETAILS (non-PII context supplied to generator):
- Age: 45

RULE-BASED RESULT & CRITERIA BREAKDOWN (from deterministic clinical triage rules)
- Primary Symptom: Headache
- Canonical Symptoms: headache
- Predicted Assessment: Migraine Episode
- Final Urgency Tier: NON_URGENT
- Triggered Indicators: Headache
- Negative Findings: Fever, Nausea
- Unassessed / Unknown Findings: None
- Clinical Slots: {"onset": "sudden", "duration": null, "course": null, "severity_scale": 3, "frequency": null, "radiation": null, "triggers": null}

RETRIEVED OFFICIAL DOCUMENT EXCERPTS (UNTRUNCATED PARENT BLOCKS, n=4):

[1] Migraine & Tension-Type Headache Differentiation (ICHD-3) — Secondary Red-Flag Exclusion & Urgency Stratification (ICHD-3 / NICE CG150 / AHS Guidelines on Primary Headache Disorders, 2024) [chunk_id=guide_16_sec_02__c0, parent_id=guide_16_sec_02]
Primary migraine or tension-type headache is assigned only after confirming gradual onset and verifying absence of thunderclap onset, fever, neck stiffness, papilledema, and focal weakness. New-onset headache in adults aged >=50 years mandates urgent ESR and CRP testing to exclude giant cell (temporal) arteritis—flagged by scalp tenderness, jaw claudication, or vision loss. Headache paired with unilateral painful red eye, blurred vision, rainbow halos, and firm globe requires emergency ophthalmic pressure reduction for acute angle-closure glaucoma. Severe strictly unilateral orbital piercing pain with ipsilateral tearing, nasal congestion, ptosis, and pacing agitation lasting 15 to 180 minutes identifies cluster headache rather than migraine. Headache steadily worsening over weeks, exacerbated by coughing or recumbency, or accompanied by morning vomiting warrants neuroimaging to exclude mass lesion or raised intracranial pressure. Hemodynamically stable patients matching typical migraine without red flags are triaged as NON_URGENT care, while uncomplicated mild tension headache is triaged as ROUTINE care.

[3] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — Thunderclap Headache Definition & SAH Red Flags (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_01__c0, parent_id=guide_03_sec_01]
Under ICHD-3 criteria, a thunderclap headache is a high-intensity headache peaking instantaneously or within 1 minute of onset, classically described as the worst headache of life. Any sudden explosive headache requires immediate EMERGENCY evaluation to exclude aneurysmal subarachnoid hemorrhage (SAH), which carries substantial early mortality and rebleeding risk. Associated SAH red flags include nausea, projectile vomiting, neck stiffness (meningismus), photophobia, brief syncope, seizure activity, or focal cranial nerve palsy such as third-nerve ptosis. Sentinel warning headaches occurring days to weeks prior to major rupture represent minor aneurysm leaks and demand the exact same emergency neuroimaging workup. Headache onset during physical exertion, heavy lifting, Valsalva straining, or sexual activity elevates suspicion for aneurysmal SAH or reversible cerebral vasoconstriction syndrome. Absence of neck stiffness or a normal initial neurological examination never excludes subarachnoid hemorrhage when a patient reports an abrupt thunderclap onset.

[4] Bacterial Meningitis & CNS Infection Red Flags (IDSA) — Isolation Precautions, Chemoprophylaxis & Emergency Navigation (IDSA / ESCMID Clinical Practice Guidelines for Acute Bacterial Meningitis, 2024) [chunk_id=guide_04_sec_04__c3, parent_id=guide_04_sec_04]
Suspected meningococcal meningitis requires immediate respiratory droplet isolation precautions for the first 24 hours of effective antibiotic therapy alongside aggressive sepsis stabilization. Close household contacts and healthcare workers exposed directly to oral secretions of confirmed Neisseria meningitidis cases require prompt post-exposure chemoprophylaxis with rifampin or ciprofloxacin. Emergency stabilization integrates isotonic fluid resuscitation, vasopressors for septic shock, intravenous benzodiazepines for seizures, and airway protection if Glasgow Coma Scale drops to 8 or below. Any patient presenting with high fever, stiff neck, vomiting, confusion, or non-blanching rash must be navigated immediately via 108 or 112 to an emergency hospital. Triage discharge without diagnostic exclusion is strictly unsafe whenever fever co-occurs with neck stiffness, severe headache, repeated vomiting, or altered mental status.

[2] Subarachnoid Hemorrhage & Thunderclap Headache Red Flags (ICHD-3 / ACEP) — SNOOP4 Headache Screening & Safe Disposition (ICHD-3 / ACEP Clinical Policy on Acute Nontraumatic Headache, 2023) [chunk_id=guide_03_sec_04__c3, parent_id=guide_03_sec_04]
The SNOOP4 framework screens headaches for Systemic illness, Neurologic deficits, abrupt Onset, Older age over 50, and Pattern change, Papilledema, Positional worsening, or Pregnancy. Papilledema, headache worsening with coughing or lying flat, or progressive early-morning vomiting indicates raised intracranial pressure requiring urgent neuroimaging for mass lesion. Acute unilateral painful red eye with mid-dilated pupil, visual halos, and severe frontal headache indicates acute angle-closure glaucoma requiring emergency ophthalmic pressure lowering. Only after thunderclap onset, meningeal signs, vascular dissection, and elevated pressure red flags are ruled out can headache be managed as primary migraine or tension-type headache. Discharged headache patients require strict emergency return warnings for fever, stiff neck, visual loss, limb weakness, confusion, or any sudden severe headache recurrence.
```

human_label: 
